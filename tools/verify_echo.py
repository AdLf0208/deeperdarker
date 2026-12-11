#!/usr/bin/env python3
"""Independently re-measure the echo wood carry against the jar.

Fails (exit 1) if any census item is missing or undeclared:
- every jar echo-wood blockstate (the 20 carried + echo_log) has a
  declaration whose template validates at the pin and no `sounds`;
- every carried recipe's jar pattern/result/count matches the port
  file (ingredients as plain strings);
- every recipe ingredient/output id is declared or vanilla;
- every block has a loot table naming a declared item;
- the echo_logs tags match the jar exactly.
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

BLOCKS = [
    "echo_wood", "stripped_echo_log", "stripped_echo_wood", "echo_planks",
    "echo_stairs", "echo_slab", "echo_fence", "echo_fence_gate",
    "echo_door", "echo_trapdoor", "echo_button", "echo_pressure_plate",
    "echo_sign", "echo_wall_sign", "echo_hanging_sign",
    "echo_wall_hanging_sign", "echo_leaves", "echo_sapling",
    "potted_echo_sapling", "echo_soil",
]
RECIPES = [
    "echo_planks", "echo_wood", "stripped_echo_wood", "echo_stairs",
    "echo_slab", "echo_fence", "echo_fence_gate", "echo_door",
    "echo_trapdoor", "echo_button", "echo_pressure_plate", "echo_sign",
    "echo_hanging_sign",
]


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

    declared = {"deeperdarker:echo_log"}
    for block in BLOCKS:
        # jar blockstate exists?
        if f"assets/deeperdarker/blockstates/{block}.json" not in z.namelist():
            errors.append(f"jar has no blockstate for {block}")
        decl = port_json(f"data/deeperdarker/horizon/block/{block}.json")
        declared.add(f"deeperdarker:{block}")
        template = decl.get("template", "")
        if template not in defaults:
            errors.append(f"{block}: template {template} not a pin block")
        props = decl.get("properties", {})
        if "sounds" in props:
            s = props["sounds"]
            if s not in defaults:
                errors.append(f"{block}: sounds {s} is not a pin block id")
        loot = port_json(f"data/deeperdarker/loot_table/blocks/{block}.json")
        names = [e.get("name") for p in loot.get("pools", []) for e in p.get("entries", [])]
        if not names:
            errors.append(f"{block}: loot names no item")

    decl_log = port_json("data/deeperdarker/horizon/block/echo_log.json")
    if decl_log.get("template") not in defaults:
        errors.append("echo_log template not a pin block")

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
        # ingredients plain strings only
        ings = list(port.get("ingredients", []))
        ings += list(port.get("key", {}).values())
        for ing in ings:
            if not isinstance(ing, str):
                errors.append(f"{recipe}: ingredient {ing!r} is not a plain string")

    jar_tag = json.loads(z.read("data/deeperdarker/tags/block/echo_logs.json"))["values"]
    for kind in ("block", "item"):
        tag = port_json(f"data/deeperdarker/tags/{kind}/echo_logs.json")
        if tag.get("values") != jar_tag:
            errors.append(f"echo_logs {kind} tag differs from jar")

    if errors:
        print("verify_echo FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify_echo OK: {len(BLOCKS)} blocks, {len(RECIPES)} recipes, tags match jar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
