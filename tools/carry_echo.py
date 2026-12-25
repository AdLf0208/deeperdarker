#!/usr/bin/env python3
"""Carry the echo wood set from the jar into this port (slice 4).

Source: the 1.4.1 jar's blockstates/recipes/loot/tags/lang for the echo
wood family (echo_log was declared in slice 3).

Validated against the pin BEFORE anything is written (slice 3's lesson:
an invalid block field crashes the client at load):
- every template must be a vanilla block in the prepared 26.3 facts
  (`defaults`), and its gameplay row must carry an item unless the
  declaration sets `"item": false` (potted/ wall forms);
- no `sounds` field is emitted at all: the pin requires `sounds` to
  name a vanilla *block id* (it crashes on `minecraft:wood`), and the
  oak/soul_soil templates already supply the right wood/soil sounds;
- only fields in the pin's closed `BlockProperties`/declaration schema
  are emitted (`template`, `item`, `wall_block`, empty `properties`).

Recipes are transformed from the jar to the 26.3 shape (ingredients as
plain strings, `#ns:path` for tags; patterns/results verbatim).
Loot is simplified self-drop (singular 26.3 `condition`), matching the
slices 1-3 precedent; the leaves table's shears/silk/fortune chances
and the door's half condition are recorded deviations in notes.md.
Potted sapling keeps its two-pool jar shape (flower_pot + sapling);
wall signs drop their standing form's item, as vanilla's do.

Run from the port root:  python3 tools/carry_echo.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> (template, item, wall_block or None). Validated below
# against the pin facts before any file is written.
BLOCKS = {
    "echo_wood": ("minecraft:oak_wood", True, None),
    "stripped_echo_log": ("minecraft:stripped_oak_log", True, None),
    "stripped_echo_wood": ("minecraft:stripped_oak_wood", True, None),
    "echo_planks": ("minecraft:oak_planks", True, None),
    "echo_stairs": ("minecraft:oak_stairs", True, None),
    "echo_slab": ("minecraft:oak_slab", True, None),
    "echo_fence": ("minecraft:oak_fence", True, None),
    "echo_fence_gate": ("minecraft:oak_fence_gate", True, None),
    "echo_door": ("minecraft:oak_door", True, None),
    "echo_trapdoor": ("minecraft:oak_trapdoor", True, None),
    "echo_button": ("minecraft:oak_button", True, None),
    "echo_pressure_plate": ("minecraft:oak_pressure_plate", True, None),
    "echo_sign": ("minecraft:oak_sign", True, "deeperdarker:echo_wall_sign"),
    "echo_wall_sign": ("minecraft:oak_wall_sign", False, None),
    "echo_hanging_sign": ("minecraft:oak_hanging_sign", True, "deeperdarker:echo_wall_hanging_sign"),
    "echo_wall_hanging_sign": ("minecraft:oak_wall_hanging_sign", False, None),
    "echo_leaves": ("minecraft:oak_leaves", True, None),
    "echo_sapling": ("minecraft:oak_sapling", True, None),
    "potted_echo_sapling": ("minecraft:potted_oak_sapling", False, None),
    "echo_soil": ("minecraft:soul_soil", True, None),
}

# The jar's `DDBlocks.ECHO` WoodType per sign form, carried as the
# declaration's `wood_type`. It is named in this port's namespace (the jar
# ships its editor textures under `minecraft`) because the background
# textures are generated here: gui/signs/echo.png, gui/hanging_signs/echo.png.
SIGN_WOODS = {
    "echo_sign": "deeperdarker:echo",
    "echo_wall_sign": "deeperdarker:echo",
    "echo_hanging_sign": "deeperdarker:echo",
    "echo_wall_hanging_sign": "deeperdarker:echo",
}

RECIPES = [
    "echo_planks", "echo_wood", "stripped_echo_wood", "echo_stairs",
    "echo_slab", "echo_fence", "echo_fence_gate", "echo_door",
    "echo_trapdoor", "echo_button", "echo_pressure_plate", "echo_sign",
    "echo_hanging_sign",
]

ECHO_LOGS = [
    "deeperdarker:echo_log", "deeperdarker:echo_wood",
    "deeperdarker:stripped_echo_log", "deeperdarker:stripped_echo_wood",
]

AXE_TAG = [
    "#deeperdarker:echo_logs", "deeperdarker:echo_planks",
    "deeperdarker:echo_stairs", "deeperdarker:echo_slab",
    "deeperdarker:echo_fence", "deeperdarker:echo_fence_gate",
    "deeperdarker:echo_door", "deeperdarker:echo_trapdoor",
    "deeperdarker:echo_pressure_plate", "deeperdarker:echo_button",
]


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def validate_against_pin():
    facts = json.loads((RES / "facts.json").read_text())
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]
    for block, (template, item, wall) in BLOCKS.items():
        if template not in defaults:
            raise SystemExit(f"template {template} for {block} is not a vanilla block at the pin")
        row_item = rows[defaults[template]].get("item")
        if item and row_item in (None, "minecraft:air"):
            raise SystemExit(f"template {template} for {block} has no item but item=true")
        if wall is not None and wall.split(":")[0] != "deeperdarker":
            raise SystemExit(f"wall_block {wall} not in this mod's namespace")
    # The wall targets must be declared item-less sign forms.
    for wall in ("echo_wall_sign", "echo_wall_hanging_sign"):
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
    # Keep a stable, jar-like key order: type, category, group, key/
    # ingredients, pattern, result.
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
        if block == "potted_echo_sapling":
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
                        "name": "deeperdarker:echo_sapling"}]},
                ],
            }
        elif block == "echo_wall_sign":
            table = self_drop("deeperdarker:echo_sign")
        elif block == "echo_wall_hanging_sign":
            table = self_drop("deeperdarker:echo_hanging_sign")
        else:
            table = self_drop(f"deeperdarker:{block}")
        files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(table)

    tags = {
        "data/deeperdarker/tags/block/echo_logs.json": {"values": ECHO_LOGS},
        "data/deeperdarker/tags/item/echo_logs.json": {"values": ECHO_LOGS},
        "data/minecraft/tags/block/mineable/axe.json": {"values": AXE_TAG},
        "data/minecraft/tags/block/mineable/shovel.json": {"values": ["deeperdarker:echo_soil"]},
        "data/minecraft/tags/block/mineable/hoe.json": {"values": ["deeperdarker:echo_leaves"]},
        "data/minecraft/tags/block/leaves.json": {"values": ["deeperdarker:echo_leaves"]},
        "data/minecraft/tags/block/planks.json": {"values": ["deeperdarker:echo_planks"]},
        "data/minecraft/tags/block/saplings.json": {"values": ["deeperdarker:echo_sapling"]},
        "data/minecraft/tags/block/logs_that_burn.json": {"values": ["#deeperdarker:echo_logs"]},
        "data/minecraft/tags/block/wooden_stairs.json": {"values": ["deeperdarker:echo_stairs"]},
        "data/minecraft/tags/block/wooden_slabs.json": {"values": ["deeperdarker:echo_slab"]},
        "data/minecraft/tags/block/wooden_fences.json": {"values": ["deeperdarker:echo_fence"]},
        "data/minecraft/tags/block/fence_gates.json": {"values": ["deeperdarker:echo_fence_gate"]},
        "data/minecraft/tags/block/wooden_doors.json": {"values": ["deeperdarker:echo_door"]},
        "data/minecraft/tags/block/wooden_trapdoors.json": {"values": ["deeperdarker:echo_trapdoor"]},
        "data/minecraft/tags/block/wooden_buttons.json": {"values": ["deeperdarker:echo_button"]},
        "data/minecraft/tags/block/wooden_pressure_plates.json": {"values": ["deeperdarker:echo_pressure_plate"]},
        "data/minecraft/tags/block/standing_signs.json": {"values": ["deeperdarker:echo_sign"]},
        "data/minecraft/tags/block/wall_signs.json": {"values": ["deeperdarker:echo_wall_sign"]},
        "data/minecraft/tags/block/ceiling_hanging_signs.json": {"values": ["deeperdarker:echo_hanging_sign"]},
        "data/minecraft/tags/block/wall_hanging_signs.json": {"values": ["deeperdarker:echo_wall_hanging_sign"]},
        "data/minecraft/tags/block/flower_pots.json": {"values": ["deeperdarker:potted_echo_sapling"]},
        "data/minecraft/tags/item/leaves.json": {"values": ["deeperdarker:echo_leaves"]},
        "data/minecraft/tags/item/planks.json": {"values": ["deeperdarker:echo_planks"]},
        "data/minecraft/tags/item/saplings.json": {"values": ["deeperdarker:echo_sapling"]},
        "data/minecraft/tags/item/logs_that_burn.json": {"values": ["#deeperdarker:echo_logs"]},
        "data/minecraft/tags/item/wooden_stairs.json": {"values": ["deeperdarker:echo_stairs"]},
        "data/minecraft/tags/item/wooden_slabs.json": {"values": ["deeperdarker:echo_slab"]},
        "data/minecraft/tags/item/wooden_fences.json": {"values": ["deeperdarker:echo_fence"]},
        "data/minecraft/tags/item/fence_gates.json": {"values": ["deeperdarker:echo_fence_gate"]},
        "data/minecraft/tags/item/wooden_doors.json": {"values": ["deeperdarker:echo_door"]},
        "data/minecraft/tags/item/wooden_trapdoors.json": {"values": ["deeperdarker:echo_trapdoor"]},
        "data/minecraft/tags/item/wooden_buttons.json": {"values": ["deeperdarker:echo_button"]},
        "data/minecraft/tags/item/wooden_pressure_plates.json": {"values": ["deeperdarker:echo_pressure_plate"]},
        "data/minecraft/tags/item/signs.json": {"values": ["deeperdarker:echo_sign"]},
        "data/minecraft/tags/item/hanging_signs.json": {"values": ["deeperdarker:echo_hanging_sign"]},
    }
    for rel, obj in tags.items():
        if rel.startswith("data/minecraft/"):
            # Shared vanilla tag files (slice 5 appends the bloom set
            # to them): preserve any values later slices added, then
            # append this slice's missing ones.
            path = ROOT / rel
            values = []
            if path.exists():
                values = list(json.loads(path.read_text()).get("values", []))
            for v in obj["values"]:
                if v not in values:
                    values.append(v)
            obj = {"values": values}
        files[rel] = dump(obj)

    # Lang: merge the jar's names for the new blocks into the port file.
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
        print(f"carry_echo --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} echo-wood files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
