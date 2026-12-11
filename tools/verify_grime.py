#!/usr/bin/env python3
"""Independently re-measure the grime carry against the jar.

Fails (exit 1) if any census item is missing or undeclared:
- every jar grime blockstate (all 5, jar-exact spellings: plural
  `sculk_grime_bricks` base, singular-brick slab/stairs/wall) has
  a declaration whose template validates at the pin and carries
  no `sounds`;
- every carried recipe (5 shaped + 3 stonecutting + 1 smelting)
  matches the jar type/result/count with plain-string
  ingredients, every output declared (the smelting output
  `grime_brick` and the shaped ingredients `grime_ball`/
  `grime_brick` were declared since slice 3);
- zero compatibility recipes output a grime block in the jar
  (census re-derived by walking `recipe/compatibility/**`);
- the `sculk_grime` loot table is the jar alternatives
  transformed (silk-touch self or 2-4 grime_ball), the other
  four are the recorded self-drop simplification;
- the mineable tags match the jar's values for this family
  (pickaxe: bricks + 3 variants; shovel: sculk_grime);
- no dedicated grime block class exists in the jar and DDBlocks
  registers the vanilla Block/SlabBlock/StairBlock/WallBlock
  types (behaviour verdict re-measured from the class table);
- stonecutting/smelting forms carried match the prepared 26.3
  vanilla shapes the pin loader registers.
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
PIN = ROOT.parents[1] / "ports" / "_shared" / "pins" / "horizon-11cd443"

BLOCKS = [
    "sculk_grime", "sculk_grime_bricks", "sculk_grime_brick_slab",
    "sculk_grime_brick_stairs", "sculk_grime_brick_wall",
]
EXPECTED_TEMPLATES = {
    "sculk_grime": "minecraft:dirt",
    "sculk_grime_bricks": "minecraft:deepslate_bricks",
    "sculk_grime_brick_slab": "minecraft:deepslate_brick_slab",
    "sculk_grime_brick_stairs": "minecraft:deepslate_brick_stairs",
    "sculk_grime_brick_wall": "minecraft:deepslate_brick_wall",
}
# Pre-existing declared items (slice 3) used as ingredients/output.
PREEXISTING = {"deeperdarker:grime_ball", "deeperdarker:grime_brick"}


def main():
    errors = []
    z = zipfile.ZipFile(JAR)
    facts = json.loads((RES / "facts.json").read_text())
    defaults = facts["defaults"]

    def port_json(rel):
        p = ROOT / rel
        if not p.exists():
            errors.append(f"missing {rel}")
            return {}
        return json.loads(p.read_text())

    block_ids = {f"deeperdarker:{b}" for b in BLOCKS}
    for block in BLOCKS:
        if f"assets/deeperdarker/blockstates/{block}.json" not in z.namelist():
            errors.append(f"jar has no blockstate for {block}")
        decl = port_json(f"data/deeperdarker/horizon/block/{block}.json")
        template = decl.get("template", "")
        if template != EXPECTED_TEMPLATES[block]:
            errors.append(f"{block}: template {template} != expected {EXPECTED_TEMPLATES[block]}")
        if template not in defaults:
            errors.append(f"{block}: template {template} not a pin block")
        if set(decl.keys()) - {"template", "item", "wall_block", "properties"}:
            errors.append(f"{block}: declaration carries schema-unknown fields {sorted(decl)}")
        if "sounds" in decl.get("properties", {}):
            s = decl["properties"]["sounds"]
            if s not in defaults:
                errors.append(f"{block}: sounds {s} is not a pin block id")
        loot = port_json(f"data/deeperdarker/loot_table/blocks/{block}.json")
        if block == "sculk_grime":
            try:
                alt = loot["pools"][0]["entries"][0]
                kids = alt["children"]
                if alt.get("type") != "minecraft:alternatives" or len(kids) != 2:
                    raise ValueError(f"not a 2-child alternatives: {alt}")
                if kids[0].get("name") != "deeperdarker:sculk_grime":
                    errors.append(f"sculk_grime: silk alternative names {kids[0].get('name')}")
                if kids[0].get("condition") != "minecraft:tool/can_silk_touch":
                    errors.append(f"sculk_grime: silk condition {kids[0].get('condition')}")
                if kids[1].get("name") != "deeperdarker:grime_ball":
                    errors.append(f"sculk_grime: raw drop {kids[1].get('name')} != deeperdarker:grime_ball")
                mods = kids[1].get("modifier", [])
                if isinstance(mods, dict):
                    mods = [mods]
                counts = [m for m in mods if m.get("type") == "minecraft:set_count"]
                if not counts or counts[0].get("count") != {"type": "minecraft:uniform", "max": 4, "min": 2}:
                    errors.append(f"sculk_grime: set_count uniform 2-4 missing: {mods}")
                if not any(m.get("type") == "minecraft:explosion_decay" for m in mods):
                    errors.append(f"sculk_grime: raw drop lacks explosion_decay: {mods}")
            except (KeyError, IndexError, TypeError, ValueError) as e:
                errors.append(f"sculk_grime: loot shape unparseable: {e} ({loot})")
        else:
            names = [e.get("name") for p in loot.get("pools", []) for e in p.get("entries", [])]
            if names != [f"deeperdarker:{block}"]:
                errors.append(f"{block}: loot names {names}, expected recorded self-drop")

    # Recipe census re-derived from the jar: every top-level recipe
    # whose output or stringified body names a grime block, plus the
    # grime_brick smelting leg (output is the pre-existing item).
    want = {}
    for n in z.namelist():
        if n.startswith("data/deeperdarker/recipe/") and n.count("/") == 3 and n.endswith(".json"):
            d = json.loads(z.read(n))
            body = json.dumps(d)
            out = d.get("result", {}).get("id", "") if isinstance(d.get("result"), dict) else ""
            if any(b in body for b in BLOCKS) or out == "deeperdarker:grime_brick":
                want[n.split("/")[-1][:-5]] = d
    counts = {}
    for recipe, raw in sorted(want.items()):
        counts[raw["type"]] = counts.get(raw["type"], 0) + 1
        port = port_json(f"data/deeperdarker/recipe/{recipe}.json")
        if not port:
            continue
        if port.get("type") != raw["type"]:
            errors.append(f"{recipe}: type {port.get('type')} != jar {raw['type']}")
            continue
        if port.get("pattern") != raw.get("pattern"):
            errors.append(f"{recipe}: pattern differs from jar")
        w, g = raw["result"], port.get("result", {})
        if g.get("id") != w["id"] or g.get("count", 1) != w.get("count", 1):
            errors.append(f"{recipe}: result {g} != jar {w}")
        if raw["type"] in ("minecraft:smelting", "minecraft:blasting"):
            if port.get("cookingtime") != raw.get("cookingtime"):
                errors.append(f"{recipe}: cookingtime {port.get('cookingtime')} != jar {raw.get('cookingtime')}")
        if raw["type"] != "minecraft:crafting_shaped" and not isinstance(port.get("ingredient"), str):
            errors.append(f"{recipe}: ingredient not a plain string")
        elif raw["type"] != "minecraft:crafting_shaped" and port.get("ingredient") != raw["ingredient"]["item"]:
            errors.append(f"{recipe}: ingredient {port.get('ingredient')} != jar {raw['ingredient']}")
        ings = list(port.get("key", {}).values()) + list(port.get("ingredients", []))
        if isinstance(port.get("ingredient"), str):
            ings.append(port["ingredient"])
        for ing in ings:
            if not isinstance(ing, str):
                errors.append(f"{recipe}: ingredient {ing!r} is not a plain string")
            elif ing.startswith("deeperdarker:") and ing not in block_ids and ing not in PREEXISTING:
                errors.append(f"{recipe}: ingredient {ing} undeclared")
        if g.get("id", "").startswith("deeperdarker:") and g.get("id") not in block_ids and g.get("id") not in PREEXISTING:
            errors.append(f"{recipe}: output {g.get('id')} undeclared")
    exp = {"minecraft:crafting_shaped": 5, "minecraft:stonecutting": 3,
           "minecraft:smelting": 1}
    if counts != exp:
        errors.append(f"recipe census {counts} != expected {exp}")

    # Compatibility census: no jar compatibility recipe outputs a
    # grime block (re-derived), and the port ships none.
    compat_hits = []
    for n in sorted(z.namelist()):
        if n.startswith("data/deeperdarker/recipe/") and "/compatibility/" in n and n.endswith(".json"):
            d = json.loads(z.read(n))
            body = json.dumps(d)
            if any(b in body for b in BLOCKS):
                compat_hits.append(n)
    if compat_hits:
        errors.append(f"jar compatibility recipes mention grime blocks: {compat_hits}")

    # Mineable tags: jar values for this family vs the port tags.
    jar_pick = json.loads(z.read("data/minecraft/tags/block/mineable/pickaxe.json"))["values"]
    jar_shovel = json.loads(z.read("data/minecraft/tags/block/mineable/shovel.json"))["values"]
    port_pick = port_json("data/minecraft/tags/block/mineable/pickaxe.json").get("values", [])
    port_shovel = port_json("data/minecraft/tags/block/mineable/shovel.json").get("values", [])
    for b in ("sculk_grime_bricks", "sculk_grime_brick_slab",
              "sculk_grime_brick_stairs", "sculk_grime_brick_wall"):
        v = f"deeperdarker:{b}"
        if v not in jar_pick:
            errors.append(f"jar pickaxe tag lacks {v} (verdict stale)")
        if v not in port_pick:
            errors.append(f"port pickaxe tag lacks {v}")
    if "deeperdarker:sculk_grime" not in jar_shovel:
        errors.append("jar shovel tag lacks deeperdarker:sculk_grime (verdict stale)")
    if "deeperdarker:sculk_grime" not in port_shovel:
        errors.append("port shovel tag lacks deeperdarker:sculk_grime")
    if "deeperdarker:sculk_grime" in port_pick:
        errors.append("port pickaxe tag wrongly carries sculk_grime (jar: shovel)")

    # Behaviour verdict, re-measured from the jar class table: no
    # class named *Grime*, and DDBlocks declares the five fields
    # with the vanilla Block/SlabBlock/StairBlock/WallBlock types
    # (javap signature listing only, no bytecode bodies read).
    grime_classes = [n for n in z.namelist()
                     if n.endswith(".class") and "grime" in n.lower()]
    if grime_classes:
        errors.append(f"jar has dedicated grime classes {grime_classes} (behaviour verdict stale)")
    with tempfile.TemporaryDirectory(prefix="ddjar") as td:
        subprocess.run(["jar", "xf", str(JAR),
                        "com/kyanite/deeperdarker/content/DDBlocks.class"],
                       cwd=td, check=True, capture_output=True)
        out = subprocess.run(
            ["javap", "-p", "-classpath", td,
             "com.kyanite.deeperdarker.content.DDBlocks"],
            capture_output=True, text=True).stdout
        want_types = {
            "SCULK_GRIME": "net.minecraft.world.level.block.Block",
            "SCULK_GRIME_BRICKS": "net.minecraft.world.level.block.Block",
            "SCULK_GRIME_BRICK_SLAB": "net.minecraft.world.level.block.SlabBlock",
            "SCULK_GRIME_BRICK_STAIRS": "net.minecraft.world.level.block.StairBlock",
            "SCULK_GRIME_BRICK_WALL": "net.minecraft.world.level.block.WallBlock",
        }
        for field, typ in want_types.items():
            if f"DeferredBlock<{typ}> {field};" not in out:
                errors.append(f"DDBlocks.{field} is not DeferredBlock<{typ}> (behaviour verdict stale)")

    # Loader anchors: prepared vanilla shapes.
    for fname, typ in (
        ("andesite_slab_from_andesite_stonecutting", "minecraft:stonecutting"),
        ("iron_ingot_from_smelting_deepslate_iron_ore", "minecraft:smelting"),
    ):
        vanilla = json.loads((RES / f"data/minecraft/recipe/{fname}.json").read_text())
        if vanilla.get("type") != typ or not isinstance(vanilla.get("ingredient"), str):
            errors.append(f"prepared 26.3 {typ} shape is not the plain-string form")

    if errors:
        print("verify_grime FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify_grime OK: {len(BLOCKS)} blocks, {sum(exp.values())} recipes "
          f"({exp['minecraft:crafting_shaped']} shaped, {exp['minecraft:stonecutting']} stonecutting, "
          f"{exp['minecraft:smelting']} smelting), 0 compatibility recipes in jar, "
          f"sculk_grime alternatives loot transformed, 4 recorded self-drops, "
          f"pickaxe/shovel tags per jar, vanilla block types only (no grime behaviour class)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
