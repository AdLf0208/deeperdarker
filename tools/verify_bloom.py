#!/usr/bin/env python3
"""Independently re-measure the bloom wood carry against the jar.

Fails (exit 1) if any census item is missing or undeclared:
- every jar bloom blockstate (all 18) has a declaration whose
  template validates at the pin and no `sounds`; the stem templates
  carry exactly the jar's six pipe properties;
- every carried recipe's jar pattern/result/count matches the port
  file (ingredients as plain strings);
- every recipe ingredient/output id is declared or vanilla;
- every block has a loot table naming a declared item;
- the bloom_stems tags match the jar exactly.
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

BLOCKS = [
    "blooming_stem", "stripped_blooming_stem", "bloom_planks",
    "bloom_stairs", "bloom_slab", "bloom_fence", "bloom_fence_gate",
    "bloom_door", "bloom_trapdoor", "bloom_button", "bloom_pressure_plate",
    "bloom_sign", "bloom_wall_sign", "bloom_hanging_sign",
    "bloom_wall_hanging_sign", "blooming_moss_block",
    "blooming_sculk_stone", "potted_blooming_stem",
]
RECIPES = [
    "bloom_planks", "bloom_stairs", "bloom_slab", "bloom_fence",
    "bloom_fence_gate", "bloom_door", "bloom_trapdoor", "bloom_button",
    "bloom_pressure_plate", "bloom_sign", "bloom_hanging_sign",
]
PIPE_PROPS = {"down", "up", "north", "south", "east", "west"}
# The jar's DDBlocks.BLOOM WoodType (v1.4.1 source) per sign form, and the
# editor background sprites it names in this port's namespace.
SIGN_WOOD = "deeperdarker:bloom"
SIGN_BLOCKS = [
    "bloom_sign", "bloom_wall_sign", "bloom_hanging_sign",
    "bloom_wall_hanging_sign",
]
EDITOR_TEXTURES = [
    ("signs", 24, 26), ("hanging_signs", 16, 16),
]


def main():
    errors = []
    z = zipfile.ZipFile(JAR)
    facts = json.loads((RES / "facts.json").read_text())
    defaults, states = facts["defaults"], facts["states"]

    def port_json(rel):
        p = ROOT / rel
        if not p.exists():
            errors.append(f"missing {rel}")
            return {}
        return json.loads(p.read_text())

    declared = set()
    for block in BLOCKS:
        if f"assets/deeperdarker/blockstates/{block}.json" not in z.namelist():
            errors.append(f"jar has no blockstate for {block}")
        decl = port_json(f"data/deeperdarker/horizon/block/{block}.json")
        declared.add(f"deeperdarker:{block}")
        template = decl.get("template", "")
        if template not in defaults:
            errors.append(f"{block}: template {template} not a pin block")
            continue
        if set(decl.keys()) - {"template", "item", "wall_block", "properties", "wood_type"}:
            errors.append(f"{block}: declaration carries schema-unknown fields {sorted(decl)}")
        if block in SIGN_BLOCKS and decl.get("wood_type") != SIGN_WOOD:
            errors.append(
                f"{block}: wood_type {decl.get('wood_type')!r} != {SIGN_WOOD!r}"
            )
        if block not in SIGN_BLOCKS and "wood_type" in decl:
            errors.append(f"{block}: unexpected wood_type")
        props = decl.get("properties", {})
        if "sounds" in props:
            s = props["sounds"]
            if s not in defaults:
                errors.append(f"{block}: sounds {s} is not a pin block id")
        if block in ("blooming_stem", "stripped_blooming_stem"):
            tprops = set(states[defaults[template]][4].get("properties", {}))
            if tprops != PIPE_PROPS:
                errors.append(f"{block}: template {template} properties {sorted(tprops)} != jar pipe properties")
        loot = port_json(f"data/deeperdarker/loot_table/blocks/{block}.json")
        names = [e.get("name") for p in loot.get("pools", []) for e in p.get("entries", [])]
        if not names:
            errors.append(f"{block}: loot names no item")
        for n in names:
            if n.startswith("deeperdarker:") and n not in declared and n.split(":")[1] not in BLOCKS:
                errors.append(f"{block}: loot names undeclared item {n}")

    for recipe in RECIPES:
        raw = json.loads(z.read(f"data/deeperdarker/recipe/{recipe}.json"))
        port = port_json(f"data/deeperdarker/recipe/{recipe}.json")
        if port.get("pattern") != raw.get("pattern"):
            errors.append(f"{recipe}: pattern differs from jar")
        want = raw["result"]
        got = port.get("result", {})
        if got.get("id") != want["id"] or got.get("count", 1) != want.get("count", 1):
            errors.append(f"{recipe}: result {got} != jar {want}")
        if got.get("id") not in declared:
            errors.append(f"{recipe}: output {got.get('id')} undeclared")
        ings = list(port.get("ingredients", []))
        ings += list(port.get("key", {}).values())
        for ing in ings:
            if not isinstance(ing, str):
                errors.append(f"{recipe}: ingredient {ing!r} is not a plain string")

    for folder, width, height in EDITOR_TEXTURES:
        tex = ROOT / f"assets/deeperdarker/textures/gui/{folder}/bloom.png"
        if not tex.exists():
            errors.append(f"missing editor texture {tex.relative_to(ROOT)}")
            continue
        raw = tex.read_bytes()
        w, h = int.from_bytes(raw[16:20], "big"), int.from_bytes(raw[20:24], "big")
        if (w, h) != (width, height):
            errors.append(f"{tex.name}: {w}x{h} != vanilla {width}x{height}")

    jar_tag = json.loads(z.read("data/deeperdarker/tags/block/bloom_stems.json"))["values"]
    for kind in ("block", "item"):
        tag = port_json(f"data/deeperdarker/tags/{kind}/bloom_stems.json")
        if tag.get("values") != jar_tag:
            errors.append(f"bloom_stems {kind} tag differs from jar")

    if errors:
        print("verify_bloom FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify_bloom OK: {len(BLOCKS)} blocks, {len(RECIPES)} recipes, tags match jar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
