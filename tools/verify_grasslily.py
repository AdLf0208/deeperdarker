#!/usr/bin/env python3
"""Independently re-measure the gloomy_grass/ice_lily carry.

Fails (exit 1) if any census item is missing or undeclared:
- every jar blockstate for the pair has a declaration on the
  expected pin-valid template with an item, no `sounds`, no light
  override (the recorded `blocked(no-measured-light-level)`
  verdict); gloomy_grass carries no own state properties (jar
  `""` form on the no-property short_grass template), ice_lily
  declares exactly the own `has_flower` boolean (no vanilla
  template carries that property in the prepared facts);
- loot: gloomy_grass's shears-gated self-drop pool transformed
  (singular can_shear condition, no else pool); ice_lily's
  survives_explosion self-drop transformed;
- recipes: 0 jar recipes name either id across every recipe
  subtree (the 0-recipe census), and no port recipe file exists
  for either block;
- tags: mineable/axe carries both ids (jar values);
  inside_step_sound_blocks carries the jar's whole list
  [glowing_flowers, ice_lily]; sword_efficient carries the jar's
  whole list [glowing_grass, glowing_flowers, gloomy_grass,
  ice_lily]; the createaddition compat tag stays not carried
  (slice 14 measured the packager refusing third-party
  namespaces, even though every member is now declared);
- behaviour verdicts re-measured from the jar class table (javap
  signature listing only, no bytecode bodies read): DDBlocks
  registers both blocks as DeferredBlock<Block>;
  GloomyGrassBlock extends BushBlock with canSurvive/mayPlaceOn/
  getShape and no state-property fields; IceLilyBlock extends
  BushBlock with BooleanProperty HAS_FLOWER, useItemOn,
  entityInside, getStateForPlacement, mayPlaceOn, canSurvive and
  state-dependent shapes;
- remaining count: 149 jar blockstates, port declarations now
  149 (141 prior + this pair + the slice-14 cactusflower pair + the slice-15 remaining-4 three +
  the slice-16 sculk_jaw declaration).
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

BLOCKS = {
    "gloomy_grass": ("minecraft:short_grass", {}),
    "ice_lily": ("minecraft:lily_pad", {"has_flower": {"type": "boolean"}}),
}
COMPAT_TAG = "data/createaddition/tags/item/plants.json"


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
        if block == "gloomy_grass" and set(bs.get("variants", {})) != {""}:
            errors.append(f"gloomy_grass: jar blockstate is not the \"\" form: {bs}")
        if block == "gloomy_grass":
            model = json.loads(z.read(f"assets/deeperdarker/models/block/{block}.json"))
            if model.get("parent") != "minecraft:block/cross":
                errors.append(f"gloomy_grass: jar model parent {model.get('parent')} != cross")
        if block == "ice_lily" and set(bs.get("variants", {})) != {"has_flower=false", "has_flower=true"}:
            errors.append(f"ice_lily: jar blockstate variants {sorted(bs.get('variants', {}))} != has_flower pair")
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

    # No vanilla template carries has_flower (the own-property
    # channel is required, re-derived from the prepared facts).
    for entries in facts["states"]:
        if "has_flower" in entries[4].get("properties", {}):
            errors.append(f"vanilla facts gained has_flower on {entries[0]} (verdict stale)")
            break

    # Recipe census re-derived from the jar: every recipe file in
    # every subtree naming either target id. The verdict is 0.
    hits = []
    for n in names:
        if n.startswith("data/deeperdarker/recipe/") and n.endswith(".json"):
            body = z.read(n).decode()
            if "gloomy_grass" in body or "ice_lily" in body:
                hits.append(n)
    if hits:
        errors.append(f"jar recipe census for the pair is {hits}, expected 0 (verdict stale)")
    for block in BLOCKS:
        if (ROOT / f"data/deeperdarker/recipe/{block}.json").exists():
            errors.append(f"port wrongly carries a recipe file for {block} (jar census is 0)")

    # Loot shapes.
    loot = port_json("data/deeperdarker/loot_table/blocks/gloomy_grass.json")
    try:
        if len(loot["pools"]) != 1:
            raise ValueError(f"{len(loot['pools'])} pools (jar has exactly 1)")
        pool = loot["pools"][0]
        if pool.get("condition") != "minecraft:tool/can_shear":
            raise ValueError(f"pool condition {pool.get('condition')}")
        if [e.get("name") for e in pool["entries"]] != ["deeperdarker:gloomy_grass"]:
            raise ValueError(f"entries {[e.get('name') for e in pool['entries']]}")
        if pool.get("rolls") != 1:
            raise ValueError(f"rolls {pool.get('rolls')}")
    except (KeyError, IndexError, TypeError, ValueError) as e:
        errors.append(f"gloomy_grass: loot shape unparseable: {e} ({loot})")

    loot = port_json("data/deeperdarker/loot_table/blocks/ice_lily.json")
    try:
        pool = loot["pools"][0]
        if len(loot["pools"]) != 1:
            raise ValueError(f"{len(loot['pools'])} pools")
        if pool.get("condition") != {"type": "minecraft:survives_explosion"}:
            raise ValueError(f"pool condition {pool.get('condition')}")
        if [e.get("name") for e in pool["entries"]] != ["deeperdarker:ice_lily"]:
            raise ValueError(f"entries {[e.get('name') for e in pool['entries']]}")
        if pool.get("rolls") != 1:
            raise ValueError(f"rolls {pool.get('rolls')}")
    except (KeyError, IndexError, TypeError, ValueError) as e:
        errors.append(f"ice_lily: loot shape unparseable: {e} ({loot})")

    # Tags: jar values for this family vs the port tags.
    jar_axe = json.loads(z.read("data/minecraft/tags/block/mineable/axe.json"))["values"]
    port_axe = port_json("data/minecraft/tags/block/mineable/axe.json").get("values", [])
    for block in BLOCKS:
        if f"deeperdarker:{block}" not in jar_axe:
            errors.append(f"jar axe tag lacks {block} (verdict stale)")
        if f"deeperdarker:{block}" not in port_axe:
            errors.append(f"port axe tag lacks {block}")
    for rel, want in (
        ("data/minecraft/tags/block/inside_step_sound_blocks.json",
         ["deeperdarker:glowing_flowers", "deeperdarker:ice_lily"]),
        ("data/minecraft/tags/block/sword_efficient.json",
         ["deeperdarker:glowing_grass", "deeperdarker:glowing_flowers",
          "deeperdarker:gloomy_grass", "deeperdarker:ice_lily"]),
    ):
        jar_vals = json.loads(z.read(rel))["values"]
        port_vals = port_json(rel).get("values", [])
        if jar_vals != want:
            errors.append(f"jar {rel} values {jar_vals} != {want} (verdict stale)")
        if port_vals != jar_vals:
            errors.append(f"{rel}: port values {port_vals} != jar {jar_vals}")
    # Slice 14 re-tested this compat tag now that every member
    # is declared: the packager refuses third-party namespaces
    # (measured build error), so it stays recorded-not-carried.
    if (ROOT / COMPAT_TAG).exists():
        errors.append("port wrongly carries the createaddition compat tag (packager refuses third-party namespaces)")
    compat_vals = json.loads(z.read(COMPAT_TAG))["values"]
    if "deeperdarker:gloomy_grass" not in compat_vals or "deeperdarker:gloomy_cactus" not in compat_vals:
        errors.append(f"jar {COMPAT_TAG} values changed (compat verdict stale): {compat_vals}")

    # Behaviour verdicts, re-measured from the jar class table
    # (javap signature listing only, no bytecode bodies read).
    with tempfile.TemporaryDirectory(prefix="ddgrasslily") as td:
        members = ["com/kyanite/deeperdarker/content/DDBlocks.class",
                   "com/kyanite/deeperdarker/content/blocks/vegetation/GloomyGrassBlock.class",
                   "com/kyanite/deeperdarker/content/blocks/vegetation/IceLilyBlock.class"]
        subprocess.run(["jar", "xf", str(JAR.resolve())] + members,
                       cwd=td, check=True, capture_output=True)

        def javap(cls):
            return subprocess.run(
                ["javap", "-p", "-classpath", td, cls],
                capture_output=True, text=True).stdout

        out = javap("com.kyanite.deeperdarker.content.DDBlocks")
        for field in ("GLOOMY_GRASS", "ICE_LILY"):
            needle = ("DeferredBlock<net.minecraft.world.level.block.Block> "
                      f"{field};")
            if needle not in out:
                errors.append(f"DDBlocks.{field} is not DeferredBlock<Block> (behaviour verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.vegetation.GloomyGrassBlock")
        if "extends net.minecraft.world.level.block.BushBlock" not in out:
            errors.append("GloomyGrassBlock does not extend BushBlock (verdict stale)")
        for method in ("canSurvive", "mayPlaceOn", "getShape"):
            if method not in out:
                errors.append(f"GloomyGrassBlock lost {method} (verdict stale)")
        if "BooleanProperty" in out:
            errors.append("GloomyGrassBlock gained a BooleanProperty field (verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.vegetation.IceLilyBlock")
        if "extends net.minecraft.world.level.block.BushBlock" not in out:
            errors.append("IceLilyBlock does not extend BushBlock (verdict stale)")
        if "BooleanProperty HAS_FLOWER;" not in out:
            errors.append("IceLilyBlock lost BooleanProperty HAS_FLOWER (verdict stale)")
        for method in ("useItemOn", "entityInside", "getStateForPlacement",
                       "mayPlaceOn", "canSurvive", "getCollisionShape"):
            if method not in out:
                errors.append(f"IceLilyBlock lost {method} (verdict stale)")

    # Remaining count: 149 jar blockstates; declarations now 149
    # (143 after this pair + the slice-14 cactusflower pair).
    jar_bs = sorted(Path(n).stem for n in names
                    if n.startswith("assets/deeperdarker/blockstates/") and n.endswith(".json"))
    declared = sorted(p.stem for p in (ROOT / "data/deeperdarker/horizon/block").glob("*.json"))
    if len(jar_bs) != 149:
        errors.append(f"jar blockstate count {len(jar_bs)} != 149 (verdict stale)")
    if len(declared) != 149:
        errors.append(f"port declared count {len(declared)} != 149 (141 prior + this pair + slice-14 cactusflower pair + slice-15 remaining-4 three + slice-16 sculk_jaw declaration)")
    if "sculk_jaw" not in declared:
        errors.append("sculk_jaw undeclared (slice 16 carries its declaration piece)")

    if errors:
        print("verify_grasslily FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("verify_grasslily OK: 2 blocks (short_grass template; lily_pad + own has_flower boolean), "
          "0 jar recipes re-derived (census), shears-only gloomy loot + survives-explosion ice_lily loot "
          "transformed, axe/inside_step/sword_efficient tags complete per jar, createaddition compat "
          "refused by the packager (slice 14), BushBlock/HAS_FLOWER signatures re-measured, declared 149/149 (slice 16 carries sculk_jaw's declaration; its BE pieces stay blocked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
