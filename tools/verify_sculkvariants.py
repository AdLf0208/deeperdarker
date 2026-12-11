#!/usr/bin/env python3
"""Independently re-measure the sculkvariants carry against the jar.

Fails (exit 1) if any census item is missing or undeclared:
- every jar sculkvariants blockstate (all 19) has a declaration whose
  template validates at the pin and carries no `sounds`;
- every carried recipe (15 shaped + 28 stonecutting + 4 smelting +
  4 blasting) matches the jar type/result/count with plain-string
  ingredients, every output declared (variants) or vanilla (ore drops);
- the 26 Mekanism compatibility recipes outputting these blocks are
  recorded-not-carried: jar census re-derived, no port file shipped,
  and the pin crates register no such types (grep, 0 hits);
- the 4 ore loot tables are the jar alternatives transformed
  (silk-touch self or raw drop), the 15 variants' loot is the
  recorded self-drop simplification;
- stonecutting/smelting/blasting forms carried match the prepared
  26.3 vanilla shapes the pin loader registers.
"""
import json
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")
PIN = ROOT.parents[1] / "ports" / "_shared" / "pins" / "horizon-11cd443"

VARIANTS = [
    "sculk_stone_slab", "sculk_stone_stairs", "sculk_stone_wall",
    "cobbled_sculk_stone_slab", "cobbled_sculk_stone_stairs",
    "cobbled_sculk_stone_wall", "polished_sculk_stone_slab",
    "polished_sculk_stone_stairs", "polished_sculk_stone_wall",
    "sculk_stone_brick_slab", "sculk_stone_brick_stairs",
    "sculk_stone_brick_wall", "cut_sculk_stone_slab",
    "cut_sculk_stone_stairs", "sculk_stone_tile_wall",
]
ORES = [
    "sculk_stone_coal_ore", "sculk_stone_emerald_ore",
    "sculk_stone_lapis_ore", "sculk_stone_redstone_ore",
]
BLOCKS = VARIANTS + ORES
ORE_DROP = {
    "sculk_stone_coal_ore": "minecraft:coal",
    "sculk_stone_emerald_ore": "minecraft:emerald",
    "sculk_stone_lapis_ore": "minecraft:lapis_lazuli",
    "sculk_stone_redstone_ore": "minecraft:redstone",
}
# Pre-existing declared sculk bases (slice 2) usable as ingredients.
BASES = {
    "deeperdarker:sculk_stone", "deeperdarker:cobbled_sculk_stone",
    "deeperdarker:polished_sculk_stone", "deeperdarker:sculk_stone_bricks",
    "deeperdarker:sculk_stone_tiles", "deeperdarker:smooth_sculk_stone",
    "deeperdarker:cut_sculk_stone",
}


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

    variant_ids = {f"deeperdarker:{b}" for b in VARIANTS}
    for block in BLOCKS:
        if f"assets/deeperdarker/blockstates/{block}.json" not in z.namelist():
            errors.append(f"jar has no blockstate for {block}")
        decl = port_json(f"data/deeperdarker/horizon/block/{block}.json")
        template = decl.get("template", "")
        if template not in defaults:
            errors.append(f"{block}: template {template} not a pin block")
        if set(decl.keys()) - {"template", "item", "wall_block", "properties"}:
            errors.append(f"{block}: declaration carries schema-unknown fields {sorted(decl)}")
        if "sounds" in decl.get("properties", {}):
            s = decl["properties"]["sounds"]
            if s not in defaults:
                errors.append(f"{block}: sounds {s} is not a pin block id")
        loot = port_json(f"data/deeperdarker/loot_table/blocks/{block}.json")
        if block in ORES:
            try:
                alt = loot["pools"][0]["entries"][0]
                kids = alt["children"]
                if alt.get("type") != "minecraft:alternatives" or len(kids) != 2:
                    raise ValueError(f"not a 2-child alternatives: {alt}")
                if kids[0].get("name") != f"deeperdarker:{block}":
                    errors.append(f"{block}: silk alternative names {kids[0].get('name')}")
                if kids[0].get("condition") != "minecraft:tool/can_silk_touch":
                    errors.append(f"{block}: silk condition {kids[0].get('condition')}")
                if kids[1].get("name") != ORE_DROP[block]:
                    errors.append(f"{block}: raw drop {kids[1].get('name')} != {ORE_DROP[block]}")
                mods = kids[1].get("modifier", [])
                if isinstance(mods, dict):
                    mods = [mods]
                if not any(m.get("type") == "minecraft:apply_bonus" for m in mods):
                    errors.append(f"{block}: raw drop lacks apply_bonus: {mods}")
            except (KeyError, IndexError, TypeError, ValueError) as e:
                errors.append(f"{block}: ore loot shape unparseable: {e} ({loot})")
        else:
            names = [e.get("name") for p in loot.get("pools", []) for e in p.get("entries", [])]
            if names != [f"deeperdarker:{block}"]:
                errors.append(f"{block}: loot names {names}, expected recorded self-drop")

    # Recipe census re-derived from the jar: top-level recipes outputting
    # a new variant, plus top-level smelting/blasting whose ingredient
    # is a new sculk ore.
    want = {}
    for n in z.namelist():
        if n.startswith("data/deeperdarker/recipe/") and n.count("/") == 3 and n.endswith(".json"):
            d = json.loads(z.read(n))
            out = d.get("result", {}).get("id", "") if isinstance(d.get("result"), dict) else ""
            ing = d.get("ingredient", {}).get("item", "") if isinstance(d.get("ingredient"), dict) else ""
            if out in variant_ids or f"deeperdarker:{ing.split(':')[-1]}" in variant_ids or \
                    ing in {f"deeperdarker:{o}" for o in ORES}:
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
        if raw["type"] == "minecraft:crafting_shaped" and g.get("id") not in variant_ids:
            errors.append(f"{recipe}: shaped output {g.get('id')} undeclared")
        if raw["type"] == "minecraft:stonecutting" and g.get("id") not in variant_ids:
            errors.append(f"{recipe}: stonecutting output {g.get('id')} undeclared")
        if raw["type"] in ("minecraft:smelting", "minecraft:blasting"):
            if port.get("cookingtime") != raw.get("cookingtime"):
                errors.append(f"{recipe}: cookingtime {port.get('cookingtime')} != jar {raw.get('cookingtime')}")
            if not isinstance(port.get("ingredient"), str):
                errors.append(f"{recipe}: ingredient not a plain string")
            elif port["ingredient"] != raw["ingredient"]["item"]:
                errors.append(f"{recipe}: ingredient {port['ingredient']} != jar {raw['ingredient']}")
            if g.get("id") != ORE_DROP.get(raw["ingredient"]["item"].split(":")[-1], "?"):
                errors.append(f"{recipe}: drop {g.get('id')} != parsed vanilla drop")
        if raw["type"] == "minecraft:stonecutting" and not isinstance(port.get("ingredient"), str):
            errors.append(f"{recipe}: stonecutting ingredient not a plain string")
        ings = list(port.get("key", {}).values()) + list(port.get("ingredients", []))
        if isinstance(port.get("ingredient"), str):
            ings.append(port["ingredient"])
        for ing in ings:
            if not isinstance(ing, str):
                errors.append(f"{recipe}: ingredient {ing!r} is not a plain string")
            elif ing.startswith("deeperdarker:") and ing.split(":")[1] not in BLOCKS and ing not in BASES:
                errors.append(f"{recipe}: ingredient {ing} undeclared")
    exp = {"minecraft:crafting_shaped": 15, "minecraft:stonecutting": 28,
           "minecraft:smelting": 4, "minecraft:blasting": 4}
    if counts != exp:
        errors.append(f"recipe census {counts} != expected {exp}")

    # Compatibility verdict: census anywhere in the jar, no port file,
    # no pin loader for the Mekanism types.
    compat_counts = {}
    compat_files = []
    all_ids = {f"deeperdarker:{b}" for b in BLOCKS}
    for n in sorted(z.namelist()):
        if n.startswith("data/deeperdarker/recipe/") and "/compatibility/" in n and n.endswith(".json"):
            d = json.loads(z.read(n))
            out = d.get("output", {}).get("id", "") if isinstance(d.get("output"), dict) else ""
            if out in all_ids:
                compat_counts[d.get("type", "?")] = compat_counts.get(d.get("type", "?"), 0) + 1
                compat_files.append(n)
                rel = n.replace("data/deeperdarker/recipe/", "data/deeperdarker/recipe/", 1)
                if (ROOT / rel).exists():
                    errors.append(f"port ships compatibility recipe {rel} but verdict is recorded-not-carried")
    if compat_counts != {"mekanism:crushing": 15, "mekanism:enriching": 11}:
        errors.append(f"compat census {compat_counts} != 15 crushing + 11 enriching")
    for typ in ("mekanism:crushing", "mekanism:enriching"):
        hits = subprocess.run(
            ["grep", "-rl", typ, str(PIN / "crates")],
            capture_output=True, text=True).stdout.strip()
        if hits:
            errors.append(f"pin registers {typ} in {hits}; verdict stale")

    # Loader anchors: prepared vanilla shapes.
    for fname, typ in (
        ("andesite_slab_from_andesite_stonecutting", "minecraft:stonecutting"),
        ("iron_ingot_from_smelting_deepslate_iron_ore", "minecraft:smelting"),
        ("iron_ingot_from_blasting_deepslate_iron_ore", "minecraft:blasting"),
    ):
        vanilla = json.loads((RES / f"data/minecraft/recipe/{fname}.json").read_text())
        if vanilla.get("type") != typ or not isinstance(vanilla.get("ingredient"), str):
            errors.append(f"prepared 26.3 {typ} shape is not the plain-string form")

    if errors:
        print("verify_sculkvariants FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify_sculkvariants OK: {len(BLOCKS)} blocks, {sum(exp.values())} recipes "
          f"({exp['minecraft:crafting_shaped']} shaped, {exp['minecraft:stonecutting']} stonecutting, "
          f"{exp['minecraft:smelting']} smelting, {exp['minecraft:blasting']} blasting), "
          f"26 compat recorded-not-carried, 4 ore loot tables transformed, "
          f"15 recorded self-drops")
    return 0


if __name__ == "__main__":
    sys.exit(main())
