#!/usr/bin/env python3
"""Carry the sculk-stone variants + sculk ores from the jar (slice 8).

Source: the 1.4.1 jar's blockstates/recipes/loot/lang for the 19
remaining sculk blocks measured in slice 7 (149 jar blockstate files
minus the 107 declared by slice 6-end accounting, re-measured here:
the 15 variant forms `sculk_stone_slab/stairs/wall`, cobbled/
polished/brick sculk slab/stairs/wall, `cut_sculk_stone_slab/stairs`,
`sculk_stone_tile_wall`, and the 4 `sculk_stone_*_ore` blocks
(coal, emerald, lapis, redstone) whose iron/copper/gold/diamond
siblings were declared in slice 2).

Validated against the pin BEFORE anything is written (slices 6-7
discipline): every template must be a vanilla block in the prepared
26.3 facts with an item, only closed-schema fields are emitted
(`template`, `item`, `properties`), and no `sounds` field at all.

Recipe verdicts (measured before carrying, per recipe):
- `minecraft:crafting_shaped` (15): carried, patterns verbatim.
- `minecraft:stonecutting` (28): carried. Plain-string ingredient,
  the prepared 26.3 vanilla shape the pin's crafting loader
  registers (`andesite_slab_from_andesite_stonecutting` anchor).
- `minecraft:smelting` (4) / `minecraft:blasting` (4) for the new
  ores: carried to their parsed vanilla drops (coal, emerald,
  lapis_lazuli, redstone). Prepared vanilla
  `iron_ingot_from_smelting/blasting_deepslate_iron_ore` anchors.
- `mekanism:crushing` (15) / `mekanism:enriching` (11) compatibility
  files outputting these blocks under `recipe/compatibility/`:
  recorded-not-carried (26 files). Their types belong to Mekanism,
  which this port does not carry; the pin registers no such loader
  (verify_sculkvariants greps the pin crates, 0 hits).

Loot:
- 15 variants: simplified self-drop (singular 26.3 `condition`,
  slices 1-7 precedent). Deviation: the jar slab tables carry a
  `block_state_property type=double -> set_count 2` condition that
  is not modelled (half-state condition dropped, slice-6 slab
  precedent).
- 4 ores: jar tables carried transformed to the 26.3 shape (the
  slice-7 oreline transform: silk-touch `match_tool` ->
  `minecraft:tool/can_silk_touch`, `functions` -> `modifier`,
  `"add": false` dropped, integral floats -> ints; raw second
  alternative preserved: coal/emerald plain, lapis set_count 4-9,
  redstone set_count 4-5 + uniform_bonus_count).

Run from the port root:  python3 tools/carry_sculkvariants.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

SLAB = "minecraft:deepslate_brick_slab"
STAIRS = "minecraft:deepslate_brick_stairs"
WALL = "minecraft:deepslate_brick_wall"

# block id -> (template, loot kind). All item=true. Validated below.
BLOCKS = {
    "sculk_stone_slab": (SLAB, "self"),
    "sculk_stone_stairs": (STAIRS, "self"),
    "sculk_stone_wall": (WALL, "self"),
    "cobbled_sculk_stone_slab": (SLAB, "self"),
    "cobbled_sculk_stone_stairs": (STAIRS, "self"),
    "cobbled_sculk_stone_wall": (WALL, "self"),
    "polished_sculk_stone_slab": (SLAB, "self"),
    "polished_sculk_stone_stairs": (STAIRS, "self"),
    "polished_sculk_stone_wall": (WALL, "self"),
    "sculk_stone_brick_slab": (SLAB, "self"),
    "sculk_stone_brick_stairs": (STAIRS, "self"),
    "sculk_stone_brick_wall": (WALL, "self"),
    "cut_sculk_stone_slab": (SLAB, "self"),
    "cut_sculk_stone_stairs": (STAIRS, "self"),
    "sculk_stone_tile_wall": (WALL, "self"),
    "sculk_stone_coal_ore": ("minecraft:deepslate_coal_ore", "ore"),
    "sculk_stone_emerald_ore": ("minecraft:deepslate_emerald_ore", "ore"),
    "sculk_stone_lapis_ore": ("minecraft:deepslate_lapis_ore", "ore"),
    "sculk_stone_redstone_ore": ("minecraft:deepslate_redstone_ore", "ore"),
}

SHAPED = [
    "cobbled_sculk_stone_slab", "cobbled_sculk_stone_stairs",
    "cobbled_sculk_stone_wall", "cut_sculk_stone_slab",
    "cut_sculk_stone_stairs", "polished_sculk_stone_slab",
    "polished_sculk_stone_stairs", "polished_sculk_stone_wall",
    "sculk_stone_brick_slab", "sculk_stone_brick_stairs",
    "sculk_stone_brick_wall", "sculk_stone_slab", "sculk_stone_stairs",
    "sculk_stone_tile_wall", "sculk_stone_wall",
]

STONECUTTING = [
    "cobbled_sculk_stone_slab_from_cobbled_sculk_stone_stonecutting",
    "cobbled_sculk_stone_stairs_from_cobbled_sculk_stone_stonecutting",
    "cobbled_sculk_stone_wall_from_cobbled_sculk_stone_stonecutting",
    "cut_sculk_stone_slab_from_cut_sculk_stone_stonecutting",
    "cut_sculk_stone_slab_from_smooth_sculk_stone_stonecutting",
    "cut_sculk_stone_stairs_from_cut_sculk_stone_stonecutting",
    "cut_sculk_stone_stairs_from_smooth_sculk_stone_stonecutting",
    "polished_sculk_stone_slab_from_cobbled_sculk_stone_stonecutting",
    "polished_sculk_stone_slab_from_polished_sculk_stone_stonecutting",
    "polished_sculk_stone_stairs_from_cobbled_sculk_stone_stonecutting",
    "polished_sculk_stone_stairs_from_polished_sculk_stone_stonecutting",
    "polished_sculk_stone_wall_from_cobbled_sculk_stone_stonecutting",
    "polished_sculk_stone_wall_from_polished_sculk_stone_stonecutting",
    "sculk_stone_brick_slab_from_cobbled_sculk_stone_stonecutting",
    "sculk_stone_brick_slab_from_polished_sculk_stone_stonecutting",
    "sculk_stone_brick_slab_from_sculk_stone_bricks_stonecutting",
    "sculk_stone_brick_stairs_from_cobbled_sculk_stone_stonecutting",
    "sculk_stone_brick_stairs_from_polished_sculk_stone_stonecutting",
    "sculk_stone_brick_stairs_from_sculk_stone_bricks_stonecutting",
    "sculk_stone_brick_wall_from_cobbled_sculk_stone_stonecutting",
    "sculk_stone_brick_wall_from_polished_sculk_stone_stonecutting",
    "sculk_stone_brick_wall_from_sculk_stone_bricks_stonecutting",
    "sculk_stone_slab_from_sculk_stone_stonecutting",
    "sculk_stone_stairs_from_sculk_stone_stonecutting",
    "sculk_stone_tile_wall_from_cobbled_sculk_stone_stonecutting",
    "sculk_stone_tile_wall_from_polished_sculk_stone_stonecutting",
    "sculk_stone_tile_wall_from_sculk_stone_tiles_stonecutting",
    "sculk_stone_wall_from_sculk_stone_stonecutting",
]

SMELTING = [
    "coal_from_smelting_sculk_stone_coal_ore",
    "emerald_from_smelting_sculk_stone_emerald_ore",
    "lapis_lazuli_from_smelting_sculk_stone_lapis_ore",
    "redstone_from_smelting_sculk_stone_redstone_ore",
]
BLASTING = [
    "coal_from_blasting_sculk_stone_coal_ore",
    "emerald_from_blasting_sculk_stone_emerald_ore",
    "lapis_lazuli_from_blasting_sculk_stone_lapis_ore",
    "redstone_from_blasting_sculk_stone_redstone_ore",
]
# Recorded-not-carried: Mekanism compatibility types (see docstring).
BLOCKED_RECIPE_TYPES = ["mekanism:crushing", "mekanism:enriching"]


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def validate_against_pin():
    facts = json.loads((RES / "facts.json").read_text())
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]
    for block, (template, _kind) in BLOCKS.items():
        if template not in defaults:
            raise SystemExit(f"template {template} for {block} is not a vanilla block at the pin")
        row_item = rows[defaults[template]].get("item")
        if row_item in (None, "minecraft:air"):
            raise SystemExit(f"template {template} for {block} has no item but item=true")
    # Loader verdict evidence: prepared 26.3 vanilla files must ship
    # the plain-string forms this carry emits.
    for fname, typ in (
        ("andesite_slab_from_andesite_stonecutting", "minecraft:stonecutting"),
        ("iron_ingot_from_smelting_deepslate_iron_ore", "minecraft:smelting"),
        ("iron_ingot_from_blasting_deepslate_iron_ore", "minecraft:blasting"),
    ):
        vanilla = json.loads((RES / f"data/minecraft/recipe/{fname}.json").read_text())
        if vanilla.get("type") != typ or not isinstance(vanilla.get("ingredient"), str):
            raise SystemExit(f"prepared 26.3 {typ} shape differs from the assumed plain-string form")


def ingredient(v):
    if isinstance(v, str):
        return v
    if "item" in v:
        return v["item"]
    if "tag" in v:
        return "#" + v["tag"]
    raise SystemExit(f"unrecognised ingredient {v!r}")


def result_of(r):
    if r.get("count", 1) != 1:
        return {"count": r["count"], "id": r["id"]}
    return {"id": r["id"]}


def transform_recipe(data):
    t = data["type"]
    if t == "minecraft:crafting_shaped":
        out = {"type": t}
        for k in ("category", "group", "pattern"):
            if k in data:
                out[k] = data[k]
        if "key" in data:
            out["key"] = {k: ingredient(v) for k, v in data["key"].items()}
        out["result"] = result_of(data["result"])
        order = ["type", "category", "group", "key", "pattern", "result"]
        return {k: out[k] for k in order if k in out}
    if t == "minecraft:stonecutting":
        return {
            "type": t,
            "ingredient": ingredient(data["ingredient"]),
            "result": result_of(data["result"]),
        }
    if t in ("minecraft:smelting", "minecraft:blasting"):
        # Slice-7 field order: category, cookingtime, experience.
        out = {"type": t}
        for k in ("category", "cookingtime", "experience"):
            if k in data:
                out[k] = data[k]
        out["ingredient"] = ingredient(data["ingredient"])
        out["result"] = result_of(data["result"])
        order = ["type", "category", "cookingtime", "experience", "ingredient", "result"]
        return {k: out[k] for k in order if k in out}
    raise SystemExit(f"uncarryable recipe type {t}")


def num(v):
    if isinstance(v, float) and v.is_integer():
        return int(v)
    return v


def clean(v):
    if isinstance(v, dict):
        return {k: clean(x) for k, x in v.items()}
    if isinstance(v, list):
        return [clean(x) for x in v]
    return num(v)


def transform_function(f):
    out = {"type": f["function"]}
    for k, v in f.items():
        if k == "function":
            continue
        if k == "add" and v is False:
            continue
        out[k] = clean(v)
    return out


def transform_condition(conds):
    if len(conds) == 1:
        c = conds[0]
        if c.get("condition") == "minecraft:match_tool":
            ench = c["predicate"]["predicates"]["minecraft:enchantments"]
            if any(e.get("enchantments") == "minecraft:silk_touch" for e in ench):
                return "minecraft:tool/can_silk_touch"
        if "condition" in c and set(c) == {"condition"}:
            return {"type": c["condition"]}
    raise SystemExit(f"unrecognised loot condition(s) {conds!r}")


def transform_entry(e):
    out = {}
    for k, v in e.items():
        if k == "type":
            out["type"] = v
        elif k == "children":
            out[k] = [transform_entry(c) for c in v]
        elif k == "functions":
            mods = [transform_function(f) for f in v]
            out["modifier"] = mods[0] if len(mods) == 1 else mods
        elif k == "conditions":
            out["condition"] = transform_condition(v)
        elif k == "name":
            out[k] = v
        elif k == "weight":
            out[k] = num(v)
        else:
            raise SystemExit(f"unrecognised loot entry field {k} in {e!r}")
    order = ["type", "condition", "modifier", "name", "weight", "children"]
    return {k: out[k] for k in order if k in out}


def transform_ore_loot(data):
    pools = []
    for p in data["pools"]:
        pools.append({
            "entries": [transform_entry(e) for e in p["entries"]],
            "rolls": clean(p["rolls"]),
        })
    return {"type": data.get("type", "minecraft:block"), "pools": pools}


def self_drop(name):
    return {
        "type": "minecraft:block",
        "pools": [{
            "rolls": 1,
            "entries": [{
                "type": "minecraft:item",
                "condition": {"type": "minecraft:survives_explosion"},
                "name": name,
            }],
        }],
    }


def expected_files():
    files = {}
    z = zipfile.ZipFile(JAR)
    lang_jar = json.loads(z.read("assets/deeperdarker/lang/en_us.json"))

    for block, (template, _kind) in BLOCKS.items():
        decl = {"template": template, "properties": {}, "item": True}
        files[f"data/deeperdarker/horizon/block/{block}.json"] = dump(decl)

    for recipe in SHAPED + STONECUTTING + SMELTING + BLASTING:
        raw = json.loads(z.read(f"data/deeperdarker/recipe/{recipe}.json"))
        files[f"data/deeperdarker/recipe/{recipe}.json"] = dump(transform_recipe(raw))

    for block, (_template, kind) in BLOCKS.items():
        if kind == "ore":
            raw = json.loads(z.read(f"data/deeperdarker/loot_table/blocks/{block}.json"))
            files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(transform_ore_loot(raw))
        else:
            files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(
                self_drop(f"deeperdarker:{block}"))

    rel = "data/minecraft/tags/block/mineable/pickaxe.json"
    values = list(json.loads((ROOT / rel).read_text()).get("values", []))
    for block in BLOCKS:
        v = f"deeperdarker:{block}"
        if v not in values:
            values.append(v)
    files[rel] = dump({"values": sorted(values)})

    lang_path = ROOT / "assets/deeperdarker/lang/en_us.json"
    lang = json.loads(lang_path.read_text())
    for block in BLOCKS:
        key = f"block.deeperdarker.{block}"
        if key in lang_jar:
            lang[key] = lang_jar[key]
    lang = {k: lang[k] for k in sorted(lang)}
    files["assets/deeperdarker/lang/en_us.json"] = dump(lang)
    return files


def main():
    check = "--check" in sys.argv
    validate_against_pin()
    files = expected_files()
    bad = []
    for rel, data in sorted(files.items()):
        path = ROOT / rel
        if check:
            if not path.exists() or path.read_bytes() != data:
                bad.append(rel)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    if check:
        print(f"carry_sculkvariants --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} sculkvariants files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
