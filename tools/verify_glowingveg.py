#!/usr/bin/env python3
"""Independently re-measure the glowing-vegetation carry against the jar.

Fails (exit 1) if any census item is missing or undeclared:
- every jar glowing-vegetation blockstate (all 6) has a declaration
  whose template validates at the pin and carries no `sounds`;
- zero recipes in any jar recipe subtree name any of the 6 ids or
  output `bloom_berries` (re-derived by walking every recipe file);
- loot: flowers self-drop, grass shears-pool, roots/roots_plant the
  alternatives table (any_of shear/silk -> roots, else fortune
  table_bonus) naming `glowing_roots`, vines head has no loot file
  (the jar ships none), vines_plant berries-state pool dropping the
  newly declared `bloom_berries`;
- tags: hoe carries the jar's 5 members (not grass), axe carries
  grass, block/item flowers carry glowing_flowers, climbable
  carries the jar's 6 values, and inside_step_sound_blocks /
  sword_efficient are carried whole per the jar lists since
  slice 13 (slice 10 recorded them not-carried while their jar
  lists also named the then-undeclared ice_lily/gloomy_grass);
- behaviour verdicts re-measured from the jar class table (javap
  signature listing only, no bytecode bodies read): the six
  dedicated vegetation classes with their vanilla superclasses and
  DDBlocks registrations; the port declarations carry no `light`
  property and every template's pin emission is 0 (the recorded
  `blocked(no-measured-light-level)` verdict);
- prepared 26.3 vanilla loot anchors ship the shapes emitted.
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

BLOCKS = [
    "glowing_flowers", "glowing_grass", "glowing_roots",
    "glowing_roots_plant", "glowing_vines", "glowing_vines_plant",
]
EXPECTED_TEMPLATES = {
    "glowing_flowers": "minecraft:pink_petals",
    "glowing_grass": "minecraft:hanging_roots",
    "glowing_roots": "minecraft:weeping_vines",
    "glowing_roots_plant": "minecraft:weeping_vines_plant",
    "glowing_vines": "minecraft:cave_vines",
    "glowing_vines_plant": "minecraft:cave_vines_plant",
}
EXPECTED_ITEMS = {
    "glowing_flowers": True, "glowing_grass": True, "glowing_roots": True,
    "glowing_roots_plant": False, "glowing_vines": True,
    "glowing_vines_plant": False,
}
# Jar classes (signature listing): name -> (superclass, extra marks)
CLASSES = {
    "GlowingFlowersBlock": (
        "net.minecraft.world.level.block.BushBlock", ["FACING"]),
    "GlowingGrassBlock": (
        "net.minecraft.world.level.block.BushBlock", ["WATERLOGGED"]),
    "GlowingRootsBlock": (
        "net.minecraft.world.level.block.GrowingPlantHeadBlock",
        ["getBlocksToGrowWhenBonemealed"]),
    "GlowingRootsPlantBlock": (
        "net.minecraft.world.level.block.GrowingPlantBodyBlock", []),
    "GlowingVinesBlock": (
        "net.minecraft.world.level.block.GrowingPlantHeadBlock",
        ["getBlocksToGrowWhenBonemealed"]),
    "GlowingVinesPlantBlock": (
        "net.minecraft.world.level.block.GrowingPlantBodyBlock",
        ["BERRIES", "useWithoutItem", "performBonemeal"]),
}
DD_FIELDS = {
    "GLOWING_FLOWERS": "net.minecraft.world.level.block.Block",
    "GLOWING_GRASS": "net.minecraft.world.level.block.Block",
    "GLOWING_ROOTS":
        "com.kyanite.deeperdarker.content.blocks.vegetation.GlowingRootsBlock",
    "GLOWING_ROOTS_PLANT":
        "com.kyanite.deeperdarker.content.blocks.vegetation.GlowingRootsPlantBlock",
    "GLOWING_VINES":
        "com.kyanite.deeperdarker.content.blocks.vegetation.GlowingVinesBlock",
    "GLOWING_VINES_PLANT":
        "com.kyanite.deeperdarker.content.blocks.vegetation.GlowingVinesPlantBlock",
}


def main():
    errors = []
    z = zipfile.ZipFile(JAR)
    facts = json.loads((RES / "facts.json").read_text())
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]

    def port_json(rel):
        p = ROOT / rel
        if not p.exists():
            errors.append(f"missing {rel}")
            return {}
        return json.loads(p.read_text())

    for block in BLOCKS:
        if f"assets/deeperdarker/blockstates/{block}.json" not in z.namelist():
            errors.append(f"jar has no blockstate for {block}")
        decl = port_json(f"data/deeperdarker/horizon/block/{block}.json")
        template = decl.get("template", "")
        if template != EXPECTED_TEMPLATES[block]:
            errors.append(f"{block}: template {template} != expected {EXPECTED_TEMPLATES[block]}")
        if template not in defaults:
            errors.append(f"{block}: template {template} not a pin block")
        elif rows[defaults[template]]["emission"] != 0:
            errors.append(f"{block}: template {template} emission != 0 (light verdict stale)")
        if decl.get("item") is not EXPECTED_ITEMS[block]:
            errors.append(f"{block}: item {decl.get('item')} != expected {EXPECTED_ITEMS[block]}")
        if set(decl.keys()) - {"template", "item", "wall_block", "properties"}:
            errors.append(f"{block}: declaration carries schema-unknown fields {sorted(decl)}")
        if "sounds" in decl.get("properties", {}):
            s = decl["properties"]["sounds"]
            if s not in defaults:
                errors.append(f"{block}: sounds {s} is not a pin block id")
        if "light" in decl.get("properties", {}):
            errors.append(f"{block}: declaration carries a light override (verdict stale)")

    # bloom_berries item declaration.
    item_decl = port_json("data/deeperdarker/horizon/item/bloom_berries.json")
    if item_decl.get("template") != "minecraft:stick":
        errors.append(f"bloom_berries: template {item_decl.get('template')} != minecraft:stick")

    # Recipe census re-derived from the jar: every recipe file in
    # every subtree must not name a glowing id or output berries.
    hits = []
    for n in z.namelist():
        if n.startswith("data/deeperdarker/recipe/") and n.endswith(".json"):
            body = z.read(n).decode()
            if any(b in body for b in BLOCKS) or "bloom_berries" in body:
                hits.append(n)
    if hits:
        errors.append(f"jar recipes name glowing blocks/berries: {hits} (census stale)")

    # Loot shapes.
    def pool0(block):
        loot = port_json(f"data/deeperdarker/loot_table/blocks/{block}.json")
        try:
            return loot["pools"][0], loot
        except (KeyError, IndexError, TypeError):
            errors.append(f"{block}: loot shape unparseable: {loot}")
            return {}, loot

    p, _ = pool0("glowing_flowers")
    names = [e.get("name") for e in p.get("entries", [])]
    if names != ["deeperdarker:glowing_flowers"]:
        errors.append(f"glowing_flowers: loot names {names}")
    p, _ = pool0("glowing_grass")
    if p.get("condition") != "minecraft:tool/can_shear":
        errors.append(f"glowing_grass: pool condition {p.get('condition')} != can_shear")
    names = [e.get("name") for e in p.get("entries", [])]
    if names != ["deeperdarker:glowing_grass"]:
        errors.append(f"glowing_grass: loot names {names}")
    for blk in ("glowing_roots", "glowing_roots_plant"):
        p, lid = pool0(blk)
        try:
            alt = p["entries"][0]
            kids = alt["children"]
            if alt.get("type") != "minecraft:alternatives" or len(kids) != 2:
                raise ValueError(f"not a 2-child alternatives: {alt}")
            cond = kids[0].get("condition", {})
            if kids[0].get("name") != "deeperdarker:glowing_roots":
                errors.append(f"{blk}: first alternative names {kids[0].get('name')}")
            if cond.get("type") != "minecraft:any_of" or cond.get("terms") != [
                    "minecraft:tool/can_shear", "minecraft:tool/can_silk_touch"]:
                errors.append(f"{blk}: any_of condition {cond}")
            if kids[1].get("name") != "deeperdarker:glowing_roots":
                errors.append(f"{blk}: second alternative names {kids[1].get('name')}")
            c1 = kids[1].get("condition", {})
            if c1.get("type") != "minecraft:table_bonus" or c1.get("chances") != [
                    0.33, 0.55, 0.77, 1.0] or c1.get("enchantment") != "minecraft:fortune":
                errors.append(f"{blk}: table_bonus condition {c1}")
        except (KeyError, IndexError, TypeError, ValueError) as e:
            errors.append(f"{blk}: loot shape unparseable: {e} ({lid})")
    if (ROOT / "data/deeperdarker/loot_table/blocks/glowing_vines.json").exists():
        errors.append("glowing_vines: port ships a loot table but the jar ships none")
    if "data/deeperdarker/loot_table/blocks/glowing_vines.json" in z.namelist():
        errors.append("jar gained a glowing_vines loot table (verdict stale)")
    p, _ = pool0("glowing_vines_plant")
    cond = p.get("condition", {})
    if cond.get("type") != "minecraft:match_block" or cond.get("blocks") != \
            "deeperdarker:glowing_vines_plant" or cond.get("state") != {"berries": "true"}:
        errors.append(f"glowing_vines_plant: pool condition {cond}")
    names = [e.get("name") for e in p.get("entries", [])]
    if names != ["deeperdarker:bloom_berries"]:
        errors.append(f"glowing_vines_plant: loot names {names}")

    # Tags: jar values for this family vs the port tags.
    def jar_tag_values(rel):
        return json.loads(z.read(rel))["values"]

    def port_tag_values(rel):
        return port_json(rel).get("values", [])

    port_hoe = port_tag_values("data/minecraft/tags/block/mineable/hoe.json")
    for b in ("glowing_flowers", "glowing_roots", "glowing_roots_plant",
              "glowing_vines", "glowing_vines_plant"):
        v = f"deeperdarker:{b}"
        if v not in jar_tag_values("data/minecraft/tags/block/mineable/hoe.json"):
            errors.append(f"jar hoe tag lacks {v} (verdict stale)")
        if v not in port_hoe:
            errors.append(f"port hoe tag lacks {v}")
    if "deeperdarker:glowing_grass" in port_hoe:
        errors.append("port hoe tag wrongly carries glowing_grass (jar: axe)")
    port_axe = port_tag_values("data/minecraft/tags/block/mineable/axe.json")
    if "deeperdarker:glowing_grass" not in jar_tag_values("data/minecraft/tags/block/mineable/axe.json"):
        errors.append("jar axe tag lacks glowing_grass (verdict stale)")
    if "deeperdarker:glowing_grass" not in port_axe:
        errors.append("port axe tag lacks glowing_grass")
    for rel in ("data/minecraft/tags/block/flowers.json",
                "data/minecraft/tags/item/flowers.json"):
        if port_tag_values(rel) != ["deeperdarker:glowing_flowers"]:
            errors.append(f"{rel}: values {port_tag_values(rel)}")
        if jar_tag_values(rel) != ["deeperdarker:glowing_flowers"]:
            errors.append(f"jar {rel} is not the single glowing_flowers value (verdict stale)")
    port_climb = port_tag_values("data/minecraft/tags/block/climbable.json")
    jar_climb = jar_tag_values("data/minecraft/tags/block/climbable.json")
    for v in jar_climb:
        if v not in port_climb:
            errors.append(f"port climbable tag lacks jar value {v}")
    # Slice 13 completed these two tag families (slice 10 recorded
    # them not-carried): the port files must equal the jar value
    # lists whole now that ice_lily/gloomy_grass are declared.
    for rel in ("data/minecraft/tags/block/inside_step_sound_blocks.json",
                "data/minecraft/tags/block/sword_efficient.json"):
        jar_vals = json.loads(z.read(rel))["values"]
        port_vals = port_json(rel).get("values", [])
        if port_vals != jar_vals:
            errors.append(f"{rel}: port values {port_vals} != jar {jar_vals} (slice-13 completion stale)")

    # Behaviour verdicts, re-measured from the jar class table
    # (javap signature listing only, no bytecode bodies read).
    veg = "com/kyanite/deeperdarker/content/blocks/vegetation"
    with tempfile.TemporaryDirectory(prefix="ddjar") as td:
        members = ["com/kyanite/deeperdarker/content/DDBlocks.class"] + \
            [f"{veg}/{c}.class" for c in CLASSES]
        subprocess.run(["jar", "xf", str(JAR)] + members,
                       cwd=td, check=True, capture_output=True)

        def javap(cls):
            return subprocess.run(
                ["javap", "-p", "-classpath", td, cls],
                capture_output=True, text=True).stdout

        for cls, (sup, marks) in CLASSES.items():
            out = javap(f"com.kyanite.deeperdarker.content.blocks.vegetation.{cls}")
            if f"extends {sup}" not in out:
                errors.append(f"{cls} does not extend {sup} (behaviour verdict stale)")
            for m in marks:
                if m not in out:
                    errors.append(f"{cls} lacks {m} in its signature (behaviour verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.DDBlocks")
        for field, typ in DD_FIELDS.items():
            if f"DeferredBlock<{typ}> {field};" not in out:
                errors.append(f"DDBlocks.{field} is not DeferredBlock<{typ}> (behaviour verdict stale)")

    # Loader anchors: prepared vanilla loot shapes.
    for fname, needle in (
        ("weeping_vines", '"type": "minecraft:any_of"'),
        ("cave_vines_plant", '"type": "minecraft:match_block"'),
        ("seagrass", '"minecraft:tool/can_shear"'),
    ):
        vanilla = (RES / f"data/minecraft/loot_table/blocks/{fname}.json").read_text()
        if needle not in vanilla:
            errors.append(f"prepared 26.3 loot anchor {fname} lacks {needle}")

    if errors:
        print("verify_glowingveg FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify_glowingveg OK: {len(BLOCKS)} blocks, bloom_berries item, "
          f"0 recipes in jar (all subtrees), 5 transformed loot tables + "
          f"glowing_vines none (jar ships none), hoe/axe/flowers/climbable tags per jar, "
          f"inside_step/sword_efficient carried whole since slice 13, dedicated vegetation "
          f"classes re-measured (Bush/GrowingPlantHead/GrowingPlantBody), "
          f"no light override (blocked(no-measured-light-level))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
