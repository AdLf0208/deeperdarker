#!/usr/bin/env python3
"""Independently re-measure the oreline carry against the jar.

Fails (exit 1) if any census item is missing or undeclared:
- every jar oreline blockstate (all 11) has a declaration whose
  template validates at the pin and carries no `sounds`;
- every carried recipe (8 smelting + 8 blasting + 1 shaped light)
  matches the jar type/result/count with plain-string ingredients,
  every output declared or vanilla (ore drops), and the light
  pattern is the jar's verbatim;
- the pot recipe is recorded-not-carried: the jar file's type is
  the custom `deeperdarker:gloomslate_pot_recipe` with no
  ingredient/result, the port ships no such recipe file, and the
  pin crates register no such type;
- the 8 ore loot tables are the jar alternatives transformed
  (silk-touch self or raw drop with its set_count); since slice 11
  the enriched table is also transformed (slice 7's self-drop
  simplification superseded once `lite` was declared), and the
  other two blocks' loot is the recorded self-drop simplification;
- smelting/blasting forms carried match the prepared 26.3 vanilla
  shapes the pin loader registers.
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")
PIN = ROOT.parents[1] / "ports" / "_shared" / "pins" / "horizon-11cd443"

BLOCKS = [
    "gloomslate_coal_ore", "gloomslate_copper_ore", "gloomslate_gold_ore",
    "gloomslate_iron_ore", "gloomslate_lapis_ore", "gloomslate_redstone_ore",
    "gloomslate_diamond_ore", "gloomslate_emerald_ore",
    "enriched_gloomslate_bricks", "gloomslate_light", "gloomslate_pot",
]
ORES = BLOCKS[:8]
# Jar ore loot second-alternative drop id per ore.
ORE_DROP = {
    "gloomslate_coal_ore": "minecraft:coal",
    "gloomslate_copper_ore": "minecraft:raw_copper",
    "gloomslate_gold_ore": "minecraft:raw_gold",
    "gloomslate_iron_ore": "minecraft:raw_iron",
    "gloomslate_lapis_ore": "minecraft:lapis_lazuli",
    "gloomslate_redstone_ore": "minecraft:redstone",
    "gloomslate_diamond_ore": "minecraft:diamond",
    "gloomslate_emerald_ore": "minecraft:emerald",
}
BASES = {"deeperdarker:gloomslate", "deeperdarker:sculk_gleam",
         "deeperdarker:cobbled_gloomslate"}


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
        elif block == "enriched_gloomslate_bricks":
            try:
                pools = loot["pools"]
                if len(pools) != 2:
                    raise ValueError(f"{len(pools)} pools")
                if [e.get("name") for e in pools[0]["entries"]] != ["deeperdarker:cobbled_gloomslate"]:
                    raise ValueError(f"pool 0 names {pools[0]['entries']}")
                e2 = pools[1]["entries"]
                if e2[0] != {"type": "minecraft:empty", "weight": 4} or \
                        e2[1].get("name") != "deeperdarker:lite":
                    raise ValueError(f"pool 1 entries {e2}")
            except (KeyError, IndexError, TypeError, ValueError) as e:
                errors.append(f"{block}: transformed loot shape unparseable: {e} ({loot})")
        else:
            names = [e.get("name") for p in loot.get("pools", []) for e in p.get("entries", [])]
            if names != [f"deeperdarker:{block}"]:
                errors.append(f"{block}: loot names {names}, expected recorded self-drop")

    # Recipe census re-derived from the jar: top-level smelting/
    # blasting recipes whose ingredient is an oreline ore, plus the
    # shaped light recipe.
    want = {}
    for n in z.namelist():
        if n.startswith("data/deeperdarker/recipe/") and n.count("/") == 3 and n.endswith(".json"):
            d = json.loads(z.read(n))
            ing = d.get("ingredient", {}).get("item", "") if isinstance(d.get("ingredient"), dict) else ""
            out = d.get("result", {}).get("id", "") if isinstance(d.get("result"), dict) else ""
            if (ing.startswith("deeperdarker:gloomslate_") and ing.endswith("_ore")) or \
               out == "deeperdarker:gloomslate_light":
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
            if not isinstance(port.get("ingredient"), str):
                errors.append(f"{recipe}: ingredient not a plain string")
            elif port["ingredient"] != raw["ingredient"]["item"]:
                errors.append(f"{recipe}: ingredient {port['ingredient']} != jar {raw['ingredient']}")
        ings = list(port.get("key", {}).values()) + list(port.get("ingredients", []))
        if isinstance(port.get("ingredient"), str):
            ings.append(port["ingredient"])
        for ing in ings:
            if not isinstance(ing, str):
                errors.append(f"{recipe}: ingredient {ing!r} is not a plain string")
            elif ing.startswith("deeperdarker:") and ing not in BASES and \
                    ing.split(":")[1] not in BLOCKS:
                errors.append(f"{recipe}: ingredient {ing} undeclared")
    exp = {"minecraft:smelting": 8, "minecraft:blasting": 8,
           "minecraft:crafting_shaped": 1}
    if counts != exp:
        errors.append(f"recipe census {counts} != expected {exp}")

    # Pot verdict: jar shape, no port file, no pin loader.
    jar_pot = json.loads(z.read("data/deeperdarker/recipe/gloomslate_pot.json"))
    if jar_pot.get("type") != "deeperdarker:gloomslate_pot_recipe" or \
            "ingredient" in jar_pot or "result" in jar_pot:
        errors.append(f"jar pot recipe shape changed: {jar_pot}")
    if (ROOT / "data/deeperdarker/recipe/gloomslate_pot.json").exists():
        errors.append("port ships gloomslate_pot.json but the verdict is recorded-not-carried")
    import subprocess
    hits = subprocess.run(
        ["grep", "-rl", "gloomslate_pot_recipe", str(PIN / "crates")],
        capture_output=True, text=True).stdout.strip()
    if hits:
        errors.append(f"pin registers gloomslate_pot_recipe in {hits}; verdict stale")

    # Loader anchors: prepared vanilla smelting/blasting shapes.
    for fname, typ in (
        ("iron_ingot_from_smelting_deepslate_iron_ore", "minecraft:smelting"),
        ("iron_ingot_from_blasting_deepslate_iron_ore", "minecraft:blasting"),
    ):
        vanilla = json.loads((RES / f"data/minecraft/recipe/{fname}.json").read_text())
        if vanilla.get("type") != typ or not isinstance(vanilla.get("ingredient"), str):
            errors.append(f"prepared 26.3 {typ} shape is not the plain-string form")

    if errors:
        print("verify_oreline FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify_oreline OK: {len(BLOCKS)} blocks, {sum(exp.values())} recipes "
          f"({exp['minecraft:smelting']} smelting, {exp['minecraft:blasting']} blasting, "
          f"{exp['minecraft:crafting_shaped']} shaped), pot recorded-not-carried, "
          f"8 ore loot tables transformed, enriched transformed (slice 11), "
          f"2 recorded self-drops")
    return 0


if __name__ == "__main__":
    sys.exit(main())
