#!/usr/bin/env python3
"""Carry the ancient_temple data route (slice 2) from the 1.4.1 jar.

Run from the port root:  python3 tools/carry_temple.py [--check]

What this writes (all under the port root):

- the 46 `ancient_temple` structure templates, byte-verbatim from the jar
  (`data/deeperdarker/structure/ancient_temple/**.nbt`); the pin's
  template reader accepts the 1.21.1 `Name`/`Properties` palette shape
  and reads unknown blocks as air, so no template rewrite is needed;
- the 9 template pool files, the jigsaw structure definition, the
  structure set and the two worldgen tags, verbatim (none of them
  carries a block state, so no 26.3 upgrade applies);
- the degradation processor list with the one upgrade 26.3 requires:
  block states move from 1.21.1 `{"Name", "Properties"}` to
  `{"id", "properties"}` (the 26.3 codec refuses the old shape and the
  refusal fails the whole list). The single `ancient_vase` rule also
  changes from `random_blockstate_match` on `{safe:false,...}` to
  `random_block_match` on the block: this port registers the vase
  without the upstream `safe` property, and every vase in the
  templates is `safe=false`, so the temple-visible behaviour is the
  same 0.25 draw. All probabilities, order and vanilla outputs are
  otherwise the jar's;
- content declarations (`data/deeperdarker/horizon/block/*.json`) for
  the 23 blocks the temple route references plus the sculk-stone chain
  intermediates and `gleam_gel_block`, self-drop loot tables for them
  (the `ancient_vase` one excepted: `tools/carry_loot.py` carries the
  jar's own vase table), the four shaped recipes this slice proves in
  game, the `gleam_gel` item declaration, and the lang names taken
  from the jar's en_us.

The jar stays evidence in `ports/_shared/licence-cache/`; nothing here
copies textures or models (see `tools/gen_assets.py`, which generates
the port's own placeholder art).

Temple chest loot tables are deliberately not carried: they roll items
this port does not register yet (echo_log, soul_dust, ...), so the
placed chests name tables that do not exist this slice. Recorded in
notes.md as a blocked part, not silently dropped.
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAMPAIGN = ROOT.parents[1]
JAR = CAMPAIGN / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
DATA = ROOT / "data" / "deeperdarker"

CHECK = "--check" in sys.argv
FILES = {}


def put(rel, data):
    FILES[rel] = data


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def upgrade_state(state):
    """1.21.1 {Name, Properties} -> 26.3 {id, properties}."""
    out = {"id": state["Name"]}
    if state.get("Properties"):
        out["properties"] = state["Properties"]
    return out


def carry_worldgen(z):
    prefix = "data/deeperdarker/structure/ancient_temple/"
    templates = sorted(n for n in z.namelist() if n.startswith(prefix) and n.endswith(".nbt"))
    assert len(templates) == 46, templates
    for name in templates:
        rel = "data/deeperdarker/structure/ancient_temple/" + name[len(prefix):]
        put(rel, z.read(name))

    pools = sorted(
        n for n in z.namelist()
        if n.startswith("data/deeperdarker/worldgen/template_pool/ancient_temple/")
        and n.endswith(".json")
    )
    assert len(pools) == 9, pools
    elements = 0
    for name in pools:
        rel = "data/deeperdarker/" + name[len("data/deeperdarker/"):]
        data = json.loads(z.read(name))
        elements += len(data["elements"])
        put(rel, dump(data))
    assert elements == 46, elements

    for name in (
        "data/deeperdarker/worldgen/structure/ancient_temple.json",
        "data/deeperdarker/worldgen/structure_set/ancient_temples.json",
        "data/deeperdarker/tags/worldgen/biome/has_structure/ancient_temple.json",
        "data/deeperdarker/tags/worldgen/structure/ancient_temple.json",
    ):
        put("data/deeperdarker/" + name[len("data/deeperdarker/"):], z.read(name))

    proc = json.loads(z.read("data/deeperdarker/worldgen/processor_list/ancient_temple_degradation.json"))
    rules = proc["processors"][0]["rules"]
    assert proc["processors"][0]["processor_type"] == "minecraft:rule" and len(rules) == 29
    for rule in rules:
        inp = rule["input_predicate"]
        if inp.get("block_state", {}).get("Name") == "deeperdarker:ancient_vase":
            rule["input_predicate"] = {
                "block": "deeperdarker:ancient_vase",
                "predicate_type": "minecraft:random_block_match",
                "probability": inp["probability"],
            }
        elif "block_state" in inp:
            inp["block_state"] = upgrade_state(inp["block_state"])
        rule["output_state"] = upgrade_state(rule["output_state"])
    put("data/deeperdarker/worldgen/processor_list/ancient_temple_degradation.json", dump(proc))


STONE_PROPS = {
    "hardness": 2.5,
    "explosion_resistance": 4.5,
    "sounds": "minecraft:deepslate",
    "requires_tool": True,
}
ORE_PROPS = {
    "hardness": 4.5,
    "explosion_resistance": 3.0,
    "requires_tool": True,
    "sounds": "minecraft:deepslate",
}

# block id -> (vanilla template, property overrides, has item)
BLOCKS = {}
for name in (
    "sculk_stone", "cobbled_sculk_stone", "polished_sculk_stone",
    "sculk_stone_bricks", "sculk_stone_tiles", "smooth_sculk_stone",
    "cut_sculk_stone", "chiseled_sculk_stone", "sculk_gleam",
    "gleam_gel_block", "crystallized_amber",
):
    BLOCKS[name] = ("minecraft:deepslate", dict(STONE_PROPS), True)
BLOCKS["ancient_vase"] = ("minecraft:mangrove_roots", {}, True)

# AncientVaseBlock (v1.4.1) is a FallingBlock + SimpleWaterloggedBlock whose
# shape is three joined boxes and whose properties copy DEEPSLATE with
# strength(2, 6). No pin template is both falling and waterlogged without
# scaffolding's distance rules, so the vase keeps the waterlogged interface
# on a plain template; its own shape, hardness and tool gate are overridden
# here (the falling half stays recorded in notes.md).
VASE_SHAPE = [
    [0.1875, 0.0, 0.1875, 0.8125, 0.0625, 0.8125],
    [0.125, 0.0625, 0.125, 0.875, 0.8125, 0.875],
    [0.25, 0.8125, 0.25, 0.75, 1.0, 0.75],
]
VASE_PROPS = {
    "hardness": 2.0,
    "explosion_resistance": 6.0,
    "requires_tool": True,
    "sounds": "minecraft:decorated_pot",
    "occludes": False,
}
for name, tmpl in (
    ("sculk_stone_iron_ore", "minecraft:deepslate_iron_ore"),
    ("sculk_stone_copper_ore", "minecraft:deepslate_copper_ore"),
    ("sculk_stone_gold_ore", "minecraft:deepslate_gold_ore"),
    ("sculk_stone_diamond_ore", "minecraft:deepslate_diamond_ore"),
):
    BLOCKS[name] = (tmpl, dict(ORE_PROPS), True)
for name in ("sculk_stone_tile_stairs", "smooth_sculk_stone_stairs"):
    BLOCKS[name] = ("minecraft:stone_stairs", dict(STONE_PROPS), True)
for name in ("smooth_sculk_stone_slab", "sculk_stone_tile_slab"):
    BLOCKS[name] = ("minecraft:stone_slab", dict(STONE_PROPS), True)
for name in ("cut_sculk_stone_wall", "smooth_sculk_stone_wall"):
    BLOCKS[name] = ("minecraft:cobblestone_wall", dict(STONE_PROPS), True)
BLOCKS["sculk_vines"] = ("minecraft:cave_vines", {}, True)
BLOCKS["sculk_vines_plant"] = ("minecraft:cave_vines_plant", {}, False)
BLOCKS["sculk_tendrils"] = ("minecraft:weeping_vines", {}, True)
BLOCKS["sculk_tendrils_plant"] = ("minecraft:weeping_vines_plant", {}, False)


def self_drop(name, drop=None):
    return dump({
        "type": "minecraft:block",
        "pools": [{
            "rolls": 1,
            "entries": [{
                "type": "minecraft:item",
                "condition": {"type": "minecraft:survives_explosion"},
                "name": f"deeperdarker:{drop or name}",
            }],
        }],
    })


def shaped(pattern, key, result, count):
    return dump({
        "type": "minecraft:crafting_shaped",
        "category": "building",
        "key": key,
        "pattern": pattern,
        "result": {"count": count, "id": result},
    })


def carry_blocks(z):
    lang = json.loads(z.read("assets/deeperdarker/lang/en_us.json"))
    for name, (tmpl, props, item) in sorted(BLOCKS.items()):
        declaration = {
            "template": tmpl,
            "properties": props,
            "item": item,
        }
        if name == "crystallized_amber":
            # CrystallizedAmberBlock's own FOSSILIZED boolean: its block
            # entity generates the fossil only in that state.
            declaration["state_properties"] = {"fossilized": {"type": "boolean"}}
        if name == "ancient_vase":
            # AncientVaseBlock: DEEPSLATE properties with strength(2, 6), a
            # three-box shape and no occlusion; the jar has no block entity
            # for it (tools/carry_loot.py carries its real loot table).
            declaration["properties"] = dict(VASE_PROPS)
            declaration["shapes"] = {"default": VASE_SHAPE}
            declaration["collision_shapes"] = {"default": VASE_SHAPE}
        put(f"data/deeperdarker/horizon/block/{name}.json", dump(declaration))
        if name != "ancient_vase":
            # A growing plant's body half has no item of its own: the jar's own
            # table for it drops the head item (as vanilla's weeping_vines_plant
            # does), never the body block.
            head = {
                "sculk_vines_plant": "sculk_vines",
                "sculk_tendrils_plant": "sculk_tendrils",
            }.get(name)
            put(f"data/deeperdarker/loot_table/blocks/{name}.json", self_drop(name, head))
    put("data/deeperdarker/horizon/item/gleam_gel.json", dump({
        "template": "minecraft:stick",
    }))

    put("data/deeperdarker/recipe/polished_sculk_stone.json", shaped(
        ["SS", "SS"], {"S": "deeperdarker:cobbled_sculk_stone"},
        "deeperdarker:polished_sculk_stone", 4))
    put("data/deeperdarker/recipe/sculk_stone_bricks.json", shaped(
        ["SS", "SS"], {"S": "deeperdarker:polished_sculk_stone"},
        "deeperdarker:sculk_stone_bricks", 4))
    put("data/deeperdarker/recipe/sculk_stone_tiles.json", shaped(
        ["SS", "SS"], {"S": "deeperdarker:sculk_stone_bricks"},
        "deeperdarker:sculk_stone_tiles", 4))
    put("data/deeperdarker/recipe/gleam_gel_block.json", shaped(
        ["GGG", "GGG", "GGG"], {"G": "deeperdarker:gleam_gel"},
        "deeperdarker:gleam_gel_block", 1))

    existing = json.loads((ROOT / "data" / "minecraft" / "tags" / "block" / "mineable" / "pickaxe.json").read_text())
    values = sorted(set(existing["values"]) | {f"deeperdarker:{n}" for n in BLOCKS})
    put("data/minecraft/tags/block/mineable/pickaxe.json", dump({"values": values}))

    names = {}
    for name in BLOCKS:
        key = f"block.deeperdarker.{name}"
        if key in lang:
            names[key] = lang[key]
    if "item.deeperdarker.gleam_gel" in lang:
        names["item.deeperdarker.gleam_gel"] = lang["item.deeperdarker.gleam_gel"]
    path = ROOT / "assets" / "deeperdarker" / "lang" / "en_us.json"
    merged = json.loads(path.read_text())
    merged.update(names)
    put("assets/deeperdarker/lang/en_us.json", dump(dict(sorted(merged.items()))))


def main():
    with zipfile.ZipFile(JAR) as z:
        carry_worldgen(z)
        carry_blocks(z)
    bad = []
    for rel, data in sorted(FILES.items()):
        path = ROOT / rel
        if CHECK:
            if not path.exists() or path.read_bytes() != data:
                bad.append(rel)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    if CHECK:
        print(f"carry_temple --check: {len(FILES)} files, " + ("OK" if not bad else f"MISMATCH {bad[:10]} ({len(bad)})"))
        return 1 if bad else 0
    print(f"carry_temple: wrote {len(FILES)} files from {JAR.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
