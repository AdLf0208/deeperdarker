#!/usr/bin/env python3
"""Carry the bloom wood set from the jar into this port (slice 5).

Source: the 1.4.1 jar's blockstates/recipes/loot/tags/lang for the
bloom family (18 bloom blockstates measured).

Validated against the pin BEFORE anything is written (slices 3-4
lesson: an invalid block field crashes the client at load):
- every template must be a vanilla block in the prepared 26.3 facts
  (`defaults`), and its gameplay row must carry an item unless the
  declaration sets `"item": false` (potted/wall forms);
- the two stem templates must carry exactly the jar's six pipe
  properties (down/up/north/south/east/west) — `minecraft:mushroom_stem`
  does, checked against the facts state table;
- no `sounds` field is emitted at all: the pin requires `sounds` to
  name a vanilla *block id*, and the templates already supply the
  right sounds;
- only fields in the pin's closed declaration schema are emitted
  (`template`, `item`, `wall_block`, empty `properties`).

Recipes are transformed from the jar to the 26.3 shape (ingredients
as plain strings, `#ns:path` for tags; patterns/results verbatim).
The jar's `bloom_boat`/`bloom_chest_boat` recipes are not carried
(no boat block/entity yet — blocked entity registration).
Loot is simplified self-drop (singular 26.3 `condition`), matching
the slices 1-4 precedent; `blooming_sculk_stone`'s silk-touch vs
cobbled alternatives and the door/slab state conditions are recorded
deviations in notes.md. Potted stem keeps its two-pool jar shape
(flower_pot + blooming_stem); wall signs drop their standing form.

Vanilla tag files shared with the echo set are merged (echo values
preserved, bloom values appended), never overwritten.

Run from the port root:  python3 tools/carry_bloom.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> (template, item, wall_block or None). Validated below.
BLOCKS = {
    "blooming_stem": ("minecraft:mushroom_stem", True, None),
    "stripped_blooming_stem": ("minecraft:mushroom_stem", True, None),
    "bloom_planks": ("minecraft:oak_planks", True, None),
    "bloom_stairs": ("minecraft:oak_stairs", True, None),
    "bloom_slab": ("minecraft:oak_slab", True, None),
    "bloom_fence": ("minecraft:oak_fence", True, None),
    "bloom_fence_gate": ("minecraft:oak_fence_gate", True, None),
    "bloom_door": ("minecraft:oak_door", True, None),
    "bloom_trapdoor": ("minecraft:oak_trapdoor", True, None),
    "bloom_button": ("minecraft:oak_button", True, None),
    "bloom_pressure_plate": ("minecraft:oak_pressure_plate", True, None),
    "bloom_sign": ("minecraft:oak_sign", True, "deeperdarker:bloom_wall_sign"),
    "bloom_wall_sign": ("minecraft:oak_wall_sign", False, None),
    "bloom_hanging_sign": ("minecraft:oak_hanging_sign", True, "deeperdarker:bloom_wall_hanging_sign"),
    "bloom_wall_hanging_sign": ("minecraft:oak_wall_hanging_sign", False, None),
    "blooming_moss_block": ("minecraft:moss_block", True, None),
    "blooming_sculk_stone": ("minecraft:sculk", True, None),
    "potted_blooming_stem": ("minecraft:potted_oak_sapling", False, None),
}

# The jar's `DDBlocks.BLOOM` WoodType per sign form (see carry_echo.py);
# the editor background textures are gui/signs/bloom.png and
# gui/hanging_signs/bloom.png in this port's namespace.
SIGN_WOODS = {
    "bloom_sign": "deeperdarker:bloom",
    "bloom_wall_sign": "deeperdarker:bloom",
    "bloom_hanging_sign": "deeperdarker:bloom",
    "bloom_wall_hanging_sign": "deeperdarker:bloom",
}

RECIPES = [
    "bloom_planks", "bloom_stairs", "bloom_slab", "bloom_fence",
    "bloom_fence_gate", "bloom_door", "bloom_trapdoor", "bloom_button",
    "bloom_pressure_plate", "bloom_sign", "bloom_hanging_sign",
]

BLOOM_STEMS = [
    "deeperdarker:blooming_stem",
    "deeperdarker:stripped_blooming_stem",
]

AXE_TAG = [
    "#deeperdarker:bloom_stems", "deeperdarker:bloom_planks",
    "deeperdarker:bloom_stairs", "deeperdarker:bloom_slab",
    "deeperdarker:bloom_fence", "deeperdarker:bloom_fence_gate",
    "deeperdarker:bloom_door", "deeperdarker:bloom_trapdoor",
    "deeperdarker:bloom_pressure_plate", "deeperdarker:bloom_button",
]

# Tag files shared with earlier slices: (path, values to append).
MERGE_TAGS = [
    ("data/minecraft/tags/block/mineable/axe.json", AXE_TAG),
    ("data/minecraft/tags/block/mineable/pickaxe.json",
     ["deeperdarker:blooming_sculk_stone", "deeperdarker:blooming_moss_block"]),
    ("data/minecraft/tags/block/planks.json", ["deeperdarker:bloom_planks"]),
    ("data/minecraft/tags/block/wooden_stairs.json", ["deeperdarker:bloom_stairs"]),
    ("data/minecraft/tags/block/wooden_slabs.json", ["deeperdarker:bloom_slab"]),
    ("data/minecraft/tags/block/wooden_fences.json", ["deeperdarker:bloom_fence"]),
    ("data/minecraft/tags/block/fence_gates.json", ["deeperdarker:bloom_fence_gate"]),
    ("data/minecraft/tags/block/wooden_doors.json", ["deeperdarker:bloom_door"]),
    ("data/minecraft/tags/block/wooden_trapdoors.json", ["deeperdarker:bloom_trapdoor"]),
    ("data/minecraft/tags/block/wooden_buttons.json", ["deeperdarker:bloom_button"]),
    ("data/minecraft/tags/block/wooden_pressure_plates.json", ["deeperdarker:bloom_pressure_plate"]),
    ("data/minecraft/tags/block/standing_signs.json", ["deeperdarker:bloom_sign"]),
    ("data/minecraft/tags/block/wall_signs.json", ["deeperdarker:bloom_wall_sign"]),
    ("data/minecraft/tags/block/ceiling_hanging_signs.json", ["deeperdarker:bloom_hanging_sign"]),
    ("data/minecraft/tags/block/wall_hanging_signs.json", ["deeperdarker:bloom_wall_hanging_sign"]),
    ("data/minecraft/tags/block/flower_pots.json", ["deeperdarker:potted_blooming_stem"]),
    ("data/minecraft/tags/item/planks.json", ["deeperdarker:bloom_planks"]),
    ("data/minecraft/tags/item/wooden_stairs.json", ["deeperdarker:bloom_stairs"]),
    ("data/minecraft/tags/item/wooden_slabs.json", ["deeperdarker:bloom_slab"]),
    ("data/minecraft/tags/item/wooden_fences.json", ["deeperdarker:bloom_fence"]),
    ("data/minecraft/tags/item/fence_gates.json", ["deeperdarker:bloom_fence_gate"]),
    ("data/minecraft/tags/item/wooden_doors.json", ["deeperdarker:bloom_door"]),
    ("data/minecraft/tags/item/wooden_trapdoors.json", ["deeperdarker:bloom_trapdoor"]),
    ("data/minecraft/tags/item/wooden_buttons.json", ["deeperdarker:bloom_button"]),
    ("data/minecraft/tags/item/wooden_pressure_plates.json", ["deeperdarker:bloom_pressure_plate"]),
    ("data/minecraft/tags/item/signs.json", ["deeperdarker:bloom_sign"]),
    ("data/minecraft/tags/item/hanging_signs.json", ["deeperdarker:bloom_hanging_sign"]),
]

# Brand-new tag files (no earlier slice touched them).
NEW_TAGS = {
    "data/deeperdarker/tags/block/bloom_stems.json": {"values": BLOOM_STEMS},
    "data/deeperdarker/tags/item/bloom_stems.json": {"values": BLOOM_STEMS},
    "data/deeperdarker/tags/block/blooming_pool_replaceable.json": {
        "values": ["deeperdarker:blooming_sculk_stone", "deeperdarker:blooming_moss_block"]},
    "data/minecraft/tags/block/dirt.json": {"values": ["deeperdarker:blooming_moss_block"]},
    "data/minecraft/tags/item/dirt.json": {"values": ["deeperdarker:blooming_moss_block"]},
}


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def validate_against_pin():
    facts = json.loads((RES / "facts.json").read_text())
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows, states = facts["defaults"], gameplay["states"], facts["states"]
    for block, (template, item, wall) in BLOCKS.items():
        if template not in defaults:
            raise SystemExit(f"template {template} for {block} is not a vanilla block at the pin")
        row_item = rows[defaults[template]].get("item")
        if item and row_item in (None, "minecraft:air"):
            raise SystemExit(f"template {template} for {block} has no item but item=true")
        if wall is not None and wall.split(":")[0] != "deeperdarker":
            raise SystemExit(f"wall_block {wall} not in this mod's namespace")
    # The jar's stem blockstates are multipart on the six pipe
    # properties; the chosen template must carry exactly those.
    want = {"down", "up", "north", "south", "east", "west"}
    for block in ("blooming_stem", "stripped_blooming_stem"):
        template = BLOCKS[block][0]
        props = set(states[defaults[template]][4].get("properties", {}))
        if props != want:
            raise SystemExit(f"{block}: template {template} properties {sorted(props)} != jar pipe properties")
    for wall in ("bloom_wall_sign", "bloom_wall_hanging_sign"):
        if BLOCKS[wall][1]:
            raise SystemExit(f"{wall} must declare item=false")
    # A wood type is only accepted on a vanilla sign template.
    for block, wood in SIGN_WOODS.items():
        template = BLOCKS[block][0]
        if "sign" not in template or not template.startswith("minecraft:"):
            raise SystemExit(f"wood_type {wood} on non-sign template {template}")
        if wood.split(":")[0] != "deeperdarker":
            raise SystemExit(f"wood_type {wood} not in this mod's namespace")


# 26.3 renamed the vanilla chain item: the 1.21.1 jar names
# minecraft:chain, the prepared 26.3 root ships minecraft:iron_chain
# (data/minecraft/recipe/*_hanging_sign.json and the iron_chain model).
VANILLA_ITEM_RENAMES = {"minecraft:chain": "minecraft:iron_chain"}


def ingredient(v):
    if isinstance(v, str):
        return VANILLA_ITEM_RENAMES.get(v, v)
    if "item" in v:
        return VANILLA_ITEM_RENAMES.get(v["item"], v["item"])
    if "tag" in v:
        return "#" + v["tag"]
    raise SystemExit(f"unrecognised ingredient {v!r}")


def transform_recipe(data):
    out = {"type": data["type"]}
    for k in ("category", "group", "pattern"):
        if k in data:
            out[k] = data[k]
    if "ingredients" in data:
        out["ingredients"] = [ingredient(i) for i in data["ingredients"]]
    if "key" in data:
        out["key"] = {k: ingredient(v) for k, v in data["key"].items()}
    r = data["result"]
    result = {"id": r["id"]}
    if r.get("count", 1) != 1:
        result = {"count": r["count"], "id": r["id"]}
    out["result"] = result
    order = ["type", "category", "group", "key", "ingredients", "pattern", "result"]
    return {k: out[k] for k in order if k in out}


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

    for block, (template, item, wall) in BLOCKS.items():
        decl = {"template": template, "properties": {}, "item": item}
        if wall:
            decl["wall_block"] = wall
        if block in SIGN_WOODS:
            decl["wood_type"] = SIGN_WOODS[block]
        files[f"data/deeperdarker/horizon/block/{block}.json"] = dump(decl)

    for recipe in RECIPES:
        raw = json.loads(z.read(f"data/deeperdarker/recipe/{recipe}.json"))
        files[f"data/deeperdarker/recipe/{recipe}.json"] = dump(transform_recipe(raw))

    for block in BLOCKS:
        if block == "potted_blooming_stem":
            table = {
                "type": "minecraft:block",
                "pools": [
                    {"rolls": 1, "entries": [{
                        "type": "minecraft:item",
                        "condition": {"type": "minecraft:survives_explosion"},
                        "name": "minecraft:flower_pot"}]},
                    {"rolls": 1, "entries": [{
                        "type": "minecraft:item",
                        "condition": {"type": "minecraft:survives_explosion"},
                        "name": "deeperdarker:blooming_stem"}]},
                ],
            }
        elif block == "bloom_wall_sign":
            table = self_drop("deeperdarker:bloom_sign")
        elif block == "bloom_wall_hanging_sign":
            table = self_drop("deeperdarker:bloom_hanging_sign")
        else:
            table = self_drop(f"deeperdarker:{block}")
        files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(table)

    for rel, obj in NEW_TAGS.items():
        files[rel] = dump(obj)

    # Merge into shared vanilla tag files: keep every existing value,
    # append the bloom ones that are not already there.
    for rel, additions in MERGE_TAGS:
        path = ROOT / rel
        values = []
        if path.exists():
            values = list(json.loads(path.read_text()).get("values", []))
        for v in additions:
            if v not in values:
                values.append(v)
        if rel.endswith("mineable/pickaxe.json"):
            # carry_temple owns this file as a sorted union; keep that
            # canonical order so its --check stays green.
            values = sorted(values)
        files[rel] = dump({"values": values})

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
        print(f"carry_bloom --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} bloom-wood files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
