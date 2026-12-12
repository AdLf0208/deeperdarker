#!/usr/bin/env python3
"""Independently re-measure the remaining-4 carry (slice 15).

Fails (exit 1) if any census item is missing or undeclared:
- every jar blockstate for the three carried blocks has a
  declaration on the expected pin-valid template (`minecraft:sculk`,
  property-free) with an item, no `sounds`, no light override
  (the recorded `blocked(no-measured-light-level)` verdict);
  gloomy_geyser/infested_sculk carry no own state properties
  (their jar state set is empty), porous_sculk_gleam declares
  exactly the own `gel_level` enum "0".."6" (the jar's seven
  blockstate variants; no vanilla template carries that
  property);
- loot: gloomy_geyser single silk-gated self-drop pool (no else
  pool), infested_sculk single silk-gated pool naming
  `minecraft:sculk`, porous_sculk_gleam survives_explosion
  self-drop, all transformed;
- recipes: exactly 1 jar recipe names any carried id across
  every recipe subtree in every namespace (the pneumaticcraft
  heat-properties compat entry for gloomy_geyser),
  recorded-not-carried `blocked(pneumaticcraft:heat_properties)`
  (0 pin hits for that type id); infested_sculk and
  porous_sculk_gleam have 0;
- tags: hoe gains the three ids (preserve-and-append, jar
  relative order), sculk_jaw added last by slice 16; the
  alexsmobs/create/farmersdelight compat tags and the
  deeperdarker worldgen tags are not carried;
- behaviour verdicts re-measured from the jar class table (javap
  signature listing only, no bytecode bodies read): DDBlocks
  registers GLOOMY_GEYSER as DeferredBlock<GeyserBlock> and the
  rest as DeferredBlock<Block>; GeyserBlock extends Block with
  animateTick/stepOn; InfestedSculkBlock extends Block with
  stepOn/spawnAfterBreak; PorousSculkGleamBlock extends Block
  with GEL_LEVEL IntegerProperty, randomTick, useItemOn and the
  analog-output pair; SculkJawBlock extends BaseEntityBlock
  with BITING/CAN_BITE/newBlockEntity and SculkJawBlockEntity
  with stealXP (the standing
  `blocked(no-sculk-jaw-block-entity)`);
- remaining count: 149 jar blockstates, port declarations now
  149 (145 prior + this row's three + the slice-16 sculk_jaw
  declaration).
"""
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")
PIN_CRATES = ROOT.parents[1] / "ports" / "_shared" / "pins" / "horizon-11cd443" / "crates"
SDK_API = ROOT.parents[1] / "ports" / "_shared" / "sdk" / "11cd443" / "api-source"

BLOCKS = {
    "gloomy_geyser": ("minecraft:sculk", {}),
    "infested_sculk": ("minecraft:sculk", {}),
    "porous_sculk_gleam": ("minecraft:sculk",
                           {"gel_level": {"type": "enum",
                                          "values": ["0", "1", "2", "3", "4", "5", "6"]}}),
}
COMPAT_RECIPE = ("data/deeperdarker/recipe/compatibility/pneumaticcraft/"
                 "block_heat_properties/deeperdarker/gloomy_geyser.json")
HOE_NEW = ["deeperdarker:gloomy_geyser", "deeperdarker:porous_sculk_gleam",
           "deeperdarker:infested_sculk"]


def main():
    errors = []
    z = zipfile.ZipFile(JAR)
    names = z.namelist()
    facts = json.loads((RES / "facts.json").read_text())
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]

    def port_json(rel):
        p = ROOT / rel
        if not p.exists():
            errors.append(f"missing {rel}")
            return {}
        return json.loads(p.read_text())

    for block, (want_template, want_own) in BLOCKS.items():
        if f"assets/deeperdarker/blockstates/{block}.json" not in names:
            errors.append(f"jar has no blockstate for {block}")
        bs = json.loads(z.read(f"assets/deeperdarker/blockstates/{block}.json"))
        if block == "porous_sculk_gleam":
            want_variants = {f"gel_level={i}" for i in range(7)}
        else:
            want_variants = {""}
        if set(bs.get("variants", {})) != want_variants:
            errors.append(f"{block}: jar blockstate variants {sorted(bs.get('variants', {}))} != {sorted(want_variants)}")
        decl = port_json(f"data/deeperdarker/horizon/block/{block}.json")
        template = decl.get("template", "")
        if template != want_template:
            errors.append(f"{block}: template {template} != {want_template}")
        if template not in defaults:
            errors.append(f"{block}: template {template} not a pin block")
        elif rows[defaults[template]]["emission"] != 0:
            errors.append(f"{block}: template {template} emission != 0 (light verdict stale)")
        if decl.get("item") is not True:
            errors.append(f"{block}: item {decl.get('item')} != True")
        if set(decl.keys()) - {"template", "item", "wall_block", "properties", "state_properties"}:
            errors.append(f"{block}: declaration carries schema-unknown fields {sorted(decl)}")
        if decl.get("state_properties", {}) != want_own:
            errors.append(f"{block}: state_properties {decl.get('state_properties')} != {want_own}")
        if "sounds" in decl.get("properties", {}):
            errors.append(f"{block}: declaration emits a sounds field")
        if "light" in decl.get("properties", {}):
            errors.append(f"{block}: declaration carries a light override (verdict stale)")

    # Template state set, re-derived from the prepared facts: the
    # sculk template carries no properties, so porous's jar-exact
    # {gel_level} set needs the own-property channel.
    sculk_props = facts["states"][defaults["minecraft:sculk"]][4].get("properties", {})
    if sculk_props:
        errors.append(f"sculk template properties {sorted(sculk_props)} != [] (verdict stale)")

    # Recipe census re-derived from the jar: every recipe file in
    # every subtree (all namespaces) naming any carried id. The
    # verdict is exactly 1: the pneumaticcraft heat-properties
    # compat entry for gloomy_geyser; the other two have none.
    hits = []
    for n in names:
        if "/recipe/" in n and n.endswith(".json"):
            body = z.read(n).decode()
            if any(b in body for b in BLOCKS):
                hits.append(n)
    want_hits = [COMPAT_RECIPE]
    if hits != want_hits:
        errors.append(f"jar recipe census for the three is {hits}, expected {want_hits} (verdict stale)")
    jar_recipe = json.loads(z.read(COMPAT_RECIPE))
    if (jar_recipe.get("type") != "pneumaticcraft:heat_properties"
            or jar_recipe.get("block") != "deeperdarker:gloomy_geyser"):
        errors.append(f"jar pneumaticcraft recipe changed (verdict stale): {jar_recipe}")
    if (ROOT / COMPAT_RECIPE).exists():
        errors.append("port wrongly carries the pneumaticcraft compat recipe (recorded-not-carried)")
    for crate_root, label in ((PIN_CRATES, "pin crates"), (SDK_API, "sdk api-source")):
        hit = subprocess.run(
            ["grep", "-rln", "pneumaticcraft:heat_properties", str(crate_root)],
            capture_output=True, text=True)
        if hit.stdout.strip():
            errors.append(f"{label} gained pneumaticcraft:heat_properties hits (verdict stale): {hit.stdout[:400]}")
    for block in BLOCKS:
        if (ROOT / f"data/deeperdarker/recipe/{block}.json").exists():
            errors.append(f"port wrongly carries a recipe file for {block} (jar census is 0 crafting)")

    # Loot shapes: geyser/infested single silk-gated pools (no
    # else pool); porous a survives_explosion self-drop.
    want_entries = {
        "gloomy_geyser": ["deeperdarker:gloomy_geyser"],
        "infested_sculk": ["minecraft:sculk"],
    }
    for block, entries in want_entries.items():
        loot = port_json(f"data/deeperdarker/loot_table/blocks/{block}.json")
        try:
            if len(loot["pools"]) != 1:
                raise ValueError(f"{len(loot['pools'])} pools")
            pool = loot["pools"][0]
            if pool.get("condition") != "minecraft:tool/can_silk_touch":
                raise ValueError(f"pool condition {pool.get('condition')}")
            if [e.get("name") for e in pool["entries"]] != entries:
                raise ValueError(f"entries {[e.get('name') for e in pool['entries']]}")
            if pool.get("rolls") != 1:
                raise ValueError(f"rolls {pool.get('rolls')}")
        except (KeyError, IndexError, TypeError, ValueError) as e:
            errors.append(f"{block}: loot shape unparseable: {e} ({loot})")
    loot = port_json("data/deeperdarker/loot_table/blocks/porous_sculk_gleam.json")
    try:
        if len(loot["pools"]) != 1:
            raise ValueError(f"{len(loot['pools'])} pools")
        pool = loot["pools"][0]
        if pool.get("condition") != {"type": "minecraft:survives_explosion"}:
            raise ValueError(f"pool condition {pool.get('condition')}")
        if [e.get("name") for e in pool["entries"]] != ["deeperdarker:porous_sculk_gleam"]:
            raise ValueError(f"entries {[e.get('name') for e in pool['entries']]}")
        if pool.get("rolls") != 1:
            raise ValueError(f"rolls {pool.get('rolls')}")
    except (KeyError, IndexError, TypeError, ValueError) as e:
        errors.append(f"porous_sculk_gleam: loot shape unparseable: {e} ({loot})")

    # Tags: jar hoe values contain the three new ids (jar
    # relative order preserved); the port hoe holds them after
    # the prior members (sculk_jaw appended last by slice 16).
    jar_hoe = json.loads(z.read("data/minecraft/tags/block/mineable/hoe.json"))["values"]
    for v in HOE_NEW:
        if v not in jar_hoe:
            errors.append(f"jar hoe tag lost {v} (verdict stale)")
    if [v for v in jar_hoe if v in HOE_NEW] != HOE_NEW:
        errors.append(f"jar hoe relative order of the new three changed: {jar_hoe}")
    port_hoe = port_json("data/minecraft/tags/block/mineable/hoe.json").get("values", [])
    for v in HOE_NEW:
        if v not in port_hoe:
            errors.append(f"port hoe tag missing {v}")
    if "deeperdarker:sculk_jaw" not in port_hoe:
        errors.append("port hoe tag missing sculk_jaw (slice 16 declared it)")
    if [v for v in port_hoe if v in HOE_NEW] != HOE_NEW:
        errors.append(f"port hoe relative order of the new three is {[v for v in port_hoe if v in HOE_NEW]}, expected {HOE_NEW}")
    # Compat + worldgen tags naming the row: not carried.
    for rel in ("data/alexsmobs/tags/block/froststalker_fears.json",
                "data/create/tags/block/passive_boiler_heaters.json",
                "data/farmersdelight/tags/block/heat_sources.json",
                "data/deeperdarker/tags/block/gloomslate_replaceable.json",
                "data/deeperdarker/tags/block/overcast_column_replaceable.json",
                "data/deeperdarker/tags/block/deeplands_column_base.json",
                "data/deeperdarker/tags/block/deeplands_column_replaceable.json"):
        jar_vals = json.loads(z.read(rel))["values"]
        if not any(b in str(jar_vals) for b in ("gloomy_geyser", "infested_sculk")):
            errors.append(f"jar {rel} no longer names the row (verdict stale): {jar_vals}")
        if (ROOT / rel).exists():
            errors.append(f"port wrongly carries {rel} (recorded-not-carried)")

    # Behaviour verdicts, re-measured from the jar class table
    # (javap signature listing only, no bytecode bodies read).
    with tempfile.TemporaryDirectory(prefix="ddremaining4") as td:
        members = ["com/kyanite/deeperdarker/content/DDBlocks.class",
                   "com/kyanite/deeperdarker/content/blocks/GeyserBlock.class",
                   "com/kyanite/deeperdarker/content/blocks/InfestedSculkBlock.class",
                   "com/kyanite/deeperdarker/content/blocks/PorousSculkGleamBlock.class",
                   "com/kyanite/deeperdarker/content/blocks/SculkJawBlock.class",
                   "com/kyanite/deeperdarker/content/blocks/entity/SculkJawBlockEntity.class"]
        subprocess.run(["jar", "xf", str(JAR.resolve())] + members,
                       cwd=td, check=True, capture_output=True)

        def javap(cls):
            return subprocess.run(
                ["javap", "-p", "-classpath", td, cls],
                capture_output=True, text=True).stdout

        out = javap("com.kyanite.deeperdarker.content.DDBlocks")
        wants = (
            "DeferredBlock<com.kyanite.deeperdarker.content.blocks.GeyserBlock> GLOOMY_GEYSER;",
            "DeferredBlock<net.minecraft.world.level.block.Block> INFESTED_SCULK;",
            "DeferredBlock<net.minecraft.world.level.block.Block> POROUS_SCULK_GLEAM;",
            "DeferredBlock<net.minecraft.world.level.block.Block> SCULK_JAW;",
        )
        for needle in wants:
            if needle not in out:
                errors.append(f"DDBlocks lost `{needle}` (behaviour verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.GeyserBlock")
        if "extends net.minecraft.world.level.block.Block" not in out:
            errors.append("GeyserBlock does not extend Block (verdict stale)")
        for method in ("animateTick", "stepOn"):
            if method not in out:
                errors.append(f"GeyserBlock lost {method} (verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.InfestedSculkBlock")
        if "extends net.minecraft.world.level.block.Block" not in out:
            errors.append("InfestedSculkBlock does not extend Block (verdict stale)")
        for method in ("stepOn", "spawnAfterBreak"):
            if method not in out:
                errors.append(f"InfestedSculkBlock lost {method} (verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.PorousSculkGleamBlock")
        if "extends net.minecraft.world.level.block.Block" not in out:
            errors.append("PorousSculkGleamBlock does not extend Block (verdict stale)")
        if "IntegerProperty GEL_LEVEL;" not in out:
            errors.append("PorousSculkGleamBlock lost GEL_LEVEL (verdict stale)")
        for method in ("randomTick", "useItemOn", "hasAnalogOutputSignal", "getAnalogOutputSignal"):
            if method not in out:
                errors.append(f"PorousSculkGleamBlock lost {method} (verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.SculkJawBlock")
        if "extends net.minecraft.world.level.block.BaseEntityBlock" not in out:
            errors.append("SculkJawBlock does not extend BaseEntityBlock (verdict stale)")
        for needle in ("BooleanProperty BITING;", "BooleanProperty CAN_BITE;", "newBlockEntity"):
            if needle not in out:
                errors.append(f"SculkJawBlock lost {needle} (verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.entity.SculkJawBlockEntity")
        if "stealXP" not in out or "storedXP" not in out:
            errors.append("SculkJawBlockEntity lost its XP steal/store signatures (verdict stale)")

    # Remaining count: 149 jar blockstates; declarations now 149.
    jar_bs = sorted(Path(n).stem for n in names
                    if n.startswith("assets/deeperdarker/blockstates/") and n.endswith(".json"))
    declared = sorted(p.stem for p in (ROOT / "data/deeperdarker/horizon/block").glob("*.json"))
    if len(jar_bs) != 149:
        errors.append(f"jar blockstate count {len(jar_bs)} != 149 (verdict stale)")
    if len(declared) != 149:
        errors.append(f"port declared count {len(declared)} != 149 (145 prior + this row's three + slice-16 sculk_jaw declaration)")
    if "sculk_jaw" not in declared:
        errors.append("sculk_jaw undeclared (slice 16 carries its declaration piece)")

    if errors:
        print("verify_remaining4 FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("verify_remaining4 OK: 3 blocks (sculk template; porous + own gel_level enum 0..6), "
          "exactly 1 jar recipe re-derived (pneumaticcraft heat_properties for gloomy_geyser recorded-not-carried; infested/porous 0), "
          "silk-gated loot for gloomy_geyser (self) and infested_sculk (minecraft:sculk) transformed, survives-explosion loot for porous transformed, "
          "hoe gains the three in jar order (sculk_jaw appended last by slice 16), compat/worldgen tags not carried, "
          "GeyserBlock/InfestedSculkBlock/PorousSculkGleamBlock/SculkJawBlockEntity signatures re-measured, "
          "declared 149/149 (slice 16 carries sculk_jaw's declaration; its BE pieces stay blocked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
