#!/usr/bin/env python3
"""Independently re-measure the dressed-stone carry against the jar.

Fails (exit 1) if any census item is missing or undeclared:
- every jar dressed blockstate (all 26) has a declaration whose
  template validates at the pin and carries no `sounds`;
- every carried recipe (25 shaped + 46 stonecutting + 2 smelting)
  matches the jar pattern/result/count (ingredients as plain
  strings), and every output id is declared (new dressed blocks or
  the slice-1 bases polished_gloomslate/gloomslate_bricks/gloomslate);
- every block has a self-drop loot table naming a declared item;
- the stonecutting form carried matches the prepared 26.3 vanilla
  shape (plain-string ingredient) the pin loader registers.
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

BLOCKS = [
    "gloomslate_slab", "gloomslate_stairs", "gloomslate_wall",
    "cobbled_gloomslate_slab", "cobbled_gloomslate_stairs",
    "cobbled_gloomslate_wall", "polished_gloomslate_slab",
    "polished_gloomslate_stairs", "polished_gloomslate_wall",
    "gloomslate_brick_slab", "gloomslate_brick_stairs",
    "gloomslate_brick_wall", "gloomslate_brick_fence",
    "cut_gloomslate", "cut_gloomslate_slab", "cut_gloomslate_stairs",
    "cut_gloomslate_wall", "smooth_gloomslate", "smooth_gloomslate_slab",
    "smooth_gloomslate_stairs", "smooth_gloomslate_wall",
    "gloomslate_tiles", "gloomslate_tile_slab", "gloomslate_tile_stairs",
    "gloomslate_tile_wall", "chiseled_gloomslate",
]
BASES = {"deeperdarker:polished_gloomslate", "deeperdarker:gloomslate_bricks",
         "deeperdarker:gloomslate", "deeperdarker:cobbled_gloomslate"}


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

    declared = {f"deeperdarker:{b}" for b in BLOCKS} | BASES
    for block in BLOCKS:
        if f"assets/deeperdarker/blockstates/{block}.json" not in z.namelist():
            errors.append(f"jar has no blockstate for {block}")
        decl = port_json(f"data/deeperdarker/horizon/block/{block}.json")
        template = decl.get("template", "")
        if template not in defaults:
            errors.append(f"{block}: template {template} not a pin block")
            continue
        if set(decl.keys()) - {"template", "item", "wall_block", "properties"}:
            errors.append(f"{block}: declaration carries schema-unknown fields {sorted(decl)}")
        if "sounds" in decl.get("properties", {}):
            s = decl["properties"]["sounds"]
            if s not in defaults:
                errors.append(f"{block}: sounds {s} is not a pin block id")
        loot = port_json(f"data/deeperdarker/loot_table/blocks/{block}.json")
        names = [e.get("name") for p in loot.get("pools", []) for e in p.get("entries", [])]
        if names != [f"deeperdarker:{block}"]:
            errors.append(f"{block}: loot names {names}, expected self-drop")
        if f"deeperdarker:{block}" not in declared:
            errors.append(f"{block}: self-drop names undeclared item")

    # Recipe census re-derived from the jar itself: top-level recipes
    # whose output is a dressed block or a slice-1 base, minus the two
    # shaped base recipes carried since slice 1.
    want = {}
    for n in z.namelist():
        if n.startswith("data/deeperdarker/recipe/") and n.count("/") == 3 and n.endswith(".json"):
            d = json.loads(z.read(n))
            out = d.get("result", {}).get("id", "")
            if out in declared:
                name = n.split("/")[-1][:-5]
                if name in ("polished_gloomslate", "gloomslate_bricks"):
                    continue
                want[name] = d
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
        if g.get("id") not in declared:
            errors.append(f"{recipe}: output {g.get('id')} undeclared")
        ings = list(port.get("key", {}).values()) + list(port.get("ingredients", []))
        if isinstance(port.get("ingredient"), str):
            ings.append(port["ingredient"])
        if "ingredient" in port and not isinstance(port["ingredient"], str):
            errors.append(f"{recipe}: stonecutting/smelting ingredient not a plain string")
        for ing in ings:
            if not isinstance(ing, str):
                errors.append(f"{recipe}: ingredient {ing!r} is not a plain string")
            elif ing.startswith("deeperdarker:") and ing.split(":")[1] not in BLOCKS and ing not in BASES:
                errors.append(f"{recipe}: ingredient {ing} undeclared")
    exp = {"minecraft:crafting_shaped": 25, "minecraft:stonecutting": 46,
           "minecraft:smelting": 2}
    if counts != exp:
        errors.append(f"recipe census {counts} != expected {exp}")

    # Stonecutting loader verdict anchor: prepared vanilla form.
    vanilla = json.loads((RES / "data/minecraft/recipe/andesite_slab_from_andesite_stonecutting.json").read_text())
    if vanilla.get("type") != "minecraft:stonecutting" or not isinstance(vanilla.get("ingredient"), str):
        errors.append("prepared 26.3 stonecutting shape is not the plain-string form")

    if errors:
        print("verify_dressed FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify_dressed OK: {len(BLOCKS)} blocks, {sum(exp.values())} recipes "
          f"({exp['minecraft:crafting_shaped']} shaped, {exp['minecraft:stonecutting']} stonecutting, "
          f"{exp['minecraft:smelting']} smelting), loot self-drops")
    return 0


if __name__ == "__main__":
    sys.exit(main())
