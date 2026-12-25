#!/usr/bin/env python3
"""Generate this port's own (non-jar-derived) textures and models.

The licence gate found the upstream work GPL-3.0 as a whole, so carrying
jar assets would be lawful; this slice instead generates simple
deterministic placeholder art so the package carries zero jar-derived
bytes and `--check` can prove regeneration is stable.
Run from the port root:  python3 tools/gen_assets.py [--check]
"""
import hashlib
import json
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "deeperdarker"


def png(width, height, rows):
    """rows: list of rows, each a list of (r,g,b,a) tuples -> PNG bytes."""
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + b"".join(bytes(px) for px in row) for row in rows)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw))
            + chunk(b"IEND", b""))


def texture(kind, base, dark):
    rows = []
    for y in range(16):
        row = []
        for x in range(16):
            c = base
            if kind == "cobbled" and (x * 7 + y * 13) % 5 == 0:
                c = dark
            elif kind == "bricks" and (y % 4 == 3 or (x + (4 if (y // 4) % 2 else 0)) % 8 == 7):
                c = dark
            elif kind == "portal" and (x + y) % 3 == 0:
                c = dark
            elif kind == "heart" and (x, y) in {(3, 4), (4, 3), (11, 4), (12, 3)}:
                c = dark
            row.append((*c, 255))
        rows.append(row)
    return png(16, 16, rows)


FILES = {}


def put(rel, data):
    FILES[rel] = data


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


STONE = ["gloomslate", "cobbled_gloomslate", "polished_gloomslate", "gloomslate_bricks"]
COLOURS = {
    "gloomslate": ((74, 62, 58), (52, 44, 42)),
    "cobbled_gloomslate": ((90, 78, 72), (60, 52, 48)),
    "polished_gloomslate": ((98, 88, 82), (78, 70, 66)),
    "gloomslate_bricks": ((104, 92, 84), (58, 50, 46)),
}
for block in STONE:
    kind = "cobbled" if "cobbled" in block else "bricks" if "bricks" in block else "plain"
    base, dark = COLOURS[block]
    put(f"textures/block/{block}.png", texture(kind, base, dark))
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cube_all",
        "textures": {"all": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

# Portal: thin plane elements, purple generated texture.
put("textures/block/otherside_portal.png", texture("portal", (92, 42, 140), (58, 24, 96)))
for suffix, box in (("ew", [[0, 0, 6], [16, 16, 10]]), ("ns", [[6, 0, 0], [10, 16, 16]])):
    put(f"models/block/otherside_portal_{suffix}.json", dump({
        "textures": {"portal": "deeperdarker:block/otherside_portal"},
        "elements": [{"from": box[0], "to": box[1], "faces": {
            f: {"texture": "#portal"} for f in ("north", "south", "east", "west", "up", "down")}}],
    }))
put("blockstates/otherside_portal.json", dump({"variants": {
    "axis=x": {"model": "deeperdarker:block/otherside_portal_ns"},
    "axis=z": {"model": "deeperdarker:block/otherside_portal_ew"},
}}))

# Heart item.
put("textures/item/heart_of_the_deep.png", texture("heart", (150, 40, 90), (96, 20, 60)))
put("items/heart_of_the_deep.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/heart_of_the_deep"}}))
put("models/item/heart_of_the_deep.json", dump({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": "deeperdarker:item/heart_of_the_deep"},
}))


# Slice 2: the sculk-stone line the ancient_temple route references.
# Deterministic generated placeholder art in the same discipline as
# slice 1: distinct flat colours per family, vanilla parent models for
# stairs/slab/wall shapes, cross model for the vines. 0 jar-derived bytes.
SCULK_COLOURS = {
    "sculk_stone": ((58, 66, 70), (36, 42, 46)),
    "cobbled_sculk_stone": ((74, 82, 86), (48, 54, 58)),
    "polished_sculk_stone": ((88, 96, 100), (64, 70, 74)),
    "sculk_stone_bricks": ((96, 104, 108), (56, 62, 66)),
    "sculk_stone_tiles": ((104, 112, 116), (62, 68, 72)),
    "smooth_sculk_stone": ((112, 120, 124), (84, 90, 94)),
    "cut_sculk_stone": ((118, 126, 130), (90, 96, 100)),
    "chiseled_sculk_stone": ((100, 108, 112), (66, 72, 76)),
    "sculk_gleam": ((140, 160, 190), (96, 118, 150)),
    "gleam_gel_block": ((120, 180, 150), (76, 130, 102)),
    "ancient_vase": ((128, 84, 62), (92, 58, 42)),
    "crystallized_amber": ((190, 130, 60), (140, 92, 36)),
    "sculk_stone_iron_ore": ((58, 66, 70), (172, 150, 138)),
    "sculk_stone_copper_ore": ((58, 66, 70), (150, 96, 74)),
    "sculk_stone_gold_ore": ((58, 66, 70), (214, 176, 84)),
    "sculk_stone_diamond_ore": ((58, 66, 70), (110, 210, 198)),
}
for block, (base, dark) in SCULK_COLOURS.items():
    kind = "cobbled" if ("cobbled" in block or block.endswith("_ore")) else "plain"
    put(f"textures/block/{block}.png", texture(kind, base, dark))
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cube_all",
        "textures": {"all": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

# crystallized_amber carries the jar's `fossilized` boolean (the block entity
# only generates its fossil in that state); one model serves both values.
put("blockstates/crystallized_amber.json", dump({"variants": {
    "fossilized=false": {"model": "deeperdarker:block/crystallized_amber"},
    "fossilized=true": {"model": "deeperdarker:block/crystallized_amber"},
}}))

for block in ("sculk_stone_tile_stairs", "smooth_sculk_stone_stairs"):
    base, dark = SCULK_COLOURS["sculk_stone_tiles" if "tile" in block else "smooth_sculk_stone"]
    put(f"textures/block/{block}.png", texture("plain", base, dark))
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/stairs",
        "textures": {"bottom": f"deeperdarker:block/{block}", "side": f"deeperdarker:block/{block}", "top": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block in ("smooth_sculk_stone_slab", "sculk_stone_tile_slab"):
    base, dark = SCULK_COLOURS["smooth_sculk_stone" if block.startswith("smooth") else "sculk_stone_tiles"]
    put(f"textures/block/{block}.png", texture("plain", base, dark))
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/slab",
        "textures": {"bottom": f"deeperdarker:block/{block}", "side": f"deeperdarker:block/{block}", "top": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block in ("cut_sculk_stone_wall", "smooth_sculk_stone_wall"):
    base, dark = SCULK_COLOURS["cut_sculk_stone" if block.startswith("cut") else "smooth_sculk_stone"]
    put(f"textures/block/{block}.png", texture("plain", base, dark))
    for suffix, tmpl in (("post", "template_wall_post"), ("side", "template_wall_side"), ("side_tall", "template_wall_side_tall")):
        put(f"models/block/{block}_{suffix}.json", dump({
            "parent": f"minecraft:block/{tmpl}",
            "textures": {"wall": f"deeperdarker:block/{block}"},
        }))
    put(f"blockstates/{block}.json", dump({"multipart": [
        {"apply": {"model": f"deeperdarker:block/{block}_post"}, "when": {"up": "true"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 90}, "when": {"east": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 180}, "when": {"south": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 270}, "when": {"west": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True}, "when": {"north": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 90}, "when": {"east": "tall"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 180}, "when": {"south": "tall"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 270}, "when": {"west": "tall"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True}, "when": {"north": "tall"}},
    ]}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}_post"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block in ("sculk_vines", "sculk_vines_plant", "sculk_tendrils", "sculk_tendrils_plant"):
    put(f"textures/block/{block}.png", texture("portal", (40, 90, 110), (24, 56, 70)))
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cross",
        "textures": {"cross": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

# Slice 3: the temple chest loot families. Deterministic generated
# placeholder art, 0 jar-derived bytes. Items are plain generated
# models; echo_log is the log block the storage table rolls (side/top
# textures, cube_column models in the three axis orientations).
LOOT_ITEM_COLOURS = {
    "brittle_gloomsherd": ((150, 110, 130), (104, 70, 92)),
    "grime_ball": ((96, 104, 92), (60, 66, 56)),
    "grime_brick": ((110, 116, 100), (70, 76, 64)),
    "resonarium_upgrade_smithing_template": ((70, 150, 170), (40, 96, 110)),
    "sculk_bone": ((196, 198, 188), (150, 152, 140)),
    "sculk_transmitter": ((52, 140, 150), (32, 88, 96)),
    "soul_crystal": ((120, 170, 210), (74, 116, 152)),
    "soul_dust": ((168, 150, 120), (120, 104, 80)),
    "temple_gloomsherd": ((170, 140, 90), (120, 96, 58)),
    "ward_gloomsherd": ((110, 140, 110), (70, 98, 72)),
    "warden_carapace": ((44, 48, 58), (24, 26, 34)),
    "warden_upgrade_smithing_template": ((150, 70, 90), (96, 40, 58)),
    "wayfinder_gloomsherd": ((90, 130, 160), (54, 88, 116)),
}
for item, (base, dark) in LOOT_ITEM_COLOURS.items():
    kind = "bricks" if item == "grime_brick" else "heart"
    put(f"textures/item/{item}.png", texture(kind, base, dark))
    put(f"items/{item}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{item}"}}))
    put(f"models/item/{item}.json", dump({
        "parent": "minecraft:item/generated",
        "textures": {"layer0": f"deeperdarker:item/{item}"},
    }))

put("textures/block/echo_log.png", texture("bricks", (74, 96, 104), (48, 64, 70)))
put("textures/block/echo_log_top.png", texture("cobbled", (120, 140, 138), (84, 100, 98)))
put("models/block/echo_log.json", dump({
    "parent": "minecraft:block/cube_column",
    "textures": {"end": "deeperdarker:block/echo_log_top", "side": "deeperdarker:block/echo_log"},
}))
put("models/block/echo_log_horizontal.json", dump({
    "parent": "minecraft:block/cube_column",
    "textures": {"end": "deeperdarker:block/echo_log_top", "side": "deeperdarker:block/echo_log"},
}))
put("blockstates/echo_log.json", dump({"variants": {
    "axis=x": {"model": "deeperdarker:block/echo_log_horizontal", "x": 90, "y": 90},
    "axis=y": {"model": "deeperdarker:block/echo_log"},
    "axis=z": {"model": "deeperdarker:block/echo_log_horizontal", "x": 90},
}}))
put("models/item/echo_log.json", dump({"parent": "deeperdarker:block/echo_log"}))
put("items/echo_log.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/echo_log"}}))

# Slice 4: the echo wood set. Deterministic generated placeholder art,
# 0 jar-derived bytes. Logs are cube_column in three axis orientations
# (echo_wood/stripped blocks reuse the slice-3 log colours in new
# textures); stairs/slab use the slice-2 vanilla parents; the fence is
# a post/side multipart (the wall pattern); signs are the vanilla
# element-less particle model; sapling/potted use the cross parents.
ECHO_LOG_MODELS = {
    "echo_wood": ("echo_wood", "echo_wood"),
    "stripped_echo_log": ("stripped_echo_log", "stripped_echo_log_top"),
    "stripped_echo_wood": ("stripped_echo_wood", "stripped_echo_wood"),
}
for block, (side, end) in ECHO_LOG_MODELS.items():
    put(f"textures/block/{side}.png", texture("bricks", (74, 96, 104), (48, 64, 70)) if side == "echo_wood" else texture("bricks", (104, 124, 118), (74, 94, 88)))
    if end != side:
        put(f"textures/block/{end}.png", texture("cobbled", (120, 140, 138), (84, 100, 98)))
    for suffix in ("", "_horizontal"):
        put(f"models/block/{block}{suffix}.json", dump({
            "parent": "minecraft:block/cube_column",
            "textures": {"end": f"deeperdarker:block/{end}", "side": f"deeperdarker:block/{side}"},
        }))
    put(f"blockstates/{block}.json", dump({"variants": {
        "axis=x": {"model": f"deeperdarker:block/{block}_horizontal", "x": 90, "y": 90},
        "axis=y": {"model": f"deeperdarker:block/{block}"},
        "axis=z": {"model": f"deeperdarker:block/{block}_horizontal", "x": 90},
    }}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

put("textures/block/echo_planks.png", texture("plain", (128, 144, 138), (96, 112, 104)))
put("textures/block/echo_leaves.png", texture("portal", (64, 110, 96), (36, 66, 56)))
put("textures/block/echo_soil.png", texture("cobbled", (52, 58, 60), (32, 36, 38)))
put("textures/item/echo_sapling.png", texture("heart", (70, 130, 110), (42, 84, 68)))
put("textures/block/echo_sapling.png", texture("heart", (70, 130, 110), (42, 84, 68)))

for block, tex in (("echo_planks", "echo_planks"), ("echo_leaves", "echo_leaves"), ("echo_soil", "echo_soil")):
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cube_all",
        "textures": {"all": f"deeperdarker:block/{tex}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block, parent in (("echo_stairs", "stairs"), ("echo_slab", "slab")):
    put(f"models/block/{block}.json", dump({
        "parent": f"minecraft:block/{parent}",
        "textures": {"bottom": "deeperdarker:block/echo_planks", "side": "deeperdarker:block/echo_planks", "top": "deeperdarker:block/echo_planks"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for suffix, tmpl in (("post", "fence_post"), ("side", "fence_side"), ("side_tall", "fence_side")):
    put(f"models/block/echo_fence_{suffix}.json", dump({
        "parent": f"minecraft:block/{tmpl}",
        "textures": {"texture": "deeperdarker:block/echo_planks", "particle": "deeperdarker:block/echo_planks"},
    }))
put("blockstates/echo_fence.json", dump({"multipart": [
    {"apply": {"model": "deeperdarker:block/echo_fence_post"}},
    {"apply": {"model": "deeperdarker:block/echo_fence_side", "uvlock": True, "y": 90}, "when": {"east": "true"}},
    {"apply": {"model": "deeperdarker:block/echo_fence_side", "uvlock": True, "y": 180}, "when": {"south": "true"}},
    {"apply": {"model": "deeperdarker:block/echo_fence_side", "uvlock": True, "y": 270}, "when": {"west": "true"}},
    {"apply": {"model": "deeperdarker:block/echo_fence_side", "uvlock": True}, "when": {"north": "true"}},
]}))
put("models/item/echo_fence.json", dump({"parent": "deeperdarker:block/echo_fence_post"}))
put("items/echo_fence.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/echo_fence"}}))

for block in ("echo_fence_gate", "echo_door", "echo_trapdoor", "echo_button", "echo_pressure_plate"):
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cube_all",
        "textures": {"all": "deeperdarker:block/echo_planks"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block in ("echo_sign", "echo_hanging_sign"):
    put(f"models/block/{block}.json", dump({
        "textures": {"particle": "deeperdarker:block/echo_planks"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({
        "parent": "minecraft:item/generated",
        "textures": {"layer0": "deeperdarker:block/echo_planks"},
    }))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))
for block, model in (("echo_wall_sign", "echo_sign"), ("echo_wall_hanging_sign", "echo_hanging_sign")):
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{model}"}}}))

put("models/block/echo_sapling.json", dump({
    "parent": "minecraft:block/cross",
    "textures": {"cross": "deeperdarker:block/echo_sapling"},
}))
put("blockstates/echo_sapling.json", dump({"variants": {"": {"model": "deeperdarker:block/echo_sapling"}}}))
put("models/item/echo_sapling.json", dump({"parent": "deeperdarker:block/echo_sapling"}))
put("items/echo_sapling.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/echo_sapling"}}))
put("models/block/potted_echo_sapling.json", dump({
    "parent": "minecraft:block/flower_pot_cross",
    "textures": {"plant": "deeperdarker:block/echo_sapling"},
}))
put("blockstates/potted_echo_sapling.json", dump({"variants": {"": {"model": "deeperdarker:block/potted_echo_sapling"}}}))

# Slice 5: the bloom wood set. Deterministic generated placeholder
# art, 0 jar-derived bytes. Stems/moss/sculk are cube_all in their own
# textures (the stem's six pipe properties ride the mushroom_stem
# template; a single generated cube model stands in for the jar's
# multipart stem models); stairs/slab/fence use the slice-4 vanilla
# parents with the planks texture; signs are the particle model.
put("textures/block/bloom_planks.png", texture("plain", (182, 134, 138), (140, 96, 104)))
put("textures/block/blooming_stem.png", texture("bricks", (150, 110, 118), (110, 78, 88)))
put("textures/block/stripped_blooming_stem.png", texture("bricks", (178, 146, 152), (132, 106, 114)))
put("textures/block/blooming_moss_block.png", texture("cobbled", (96, 146, 96), (64, 104, 70)))
put("textures/block/blooming_sculk_stone.png", texture("cobbled", (74, 82, 92), (48, 54, 66)))

for block in ("blooming_stem", "stripped_blooming_stem", "bloom_planks",
              "blooming_moss_block", "blooming_sculk_stone"):
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cube_all",
        "textures": {"all": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block, parent in (("bloom_stairs", "stairs"), ("bloom_slab", "slab")):
    put(f"models/block/{block}.json", dump({
        "parent": f"minecraft:block/{parent}",
        "textures": {"bottom": "deeperdarker:block/bloom_planks", "side": "deeperdarker:block/bloom_planks", "top": "deeperdarker:block/bloom_planks"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for suffix, tmpl in (("post", "fence_post"), ("side", "fence_side"), ("side_tall", "fence_side")):
    put(f"models/block/bloom_fence_{suffix}.json", dump({
        "parent": f"minecraft:block/{tmpl}",
        "textures": {"texture": "deeperdarker:block/bloom_planks", "particle": "deeperdarker:block/bloom_planks"},
    }))
put("blockstates/bloom_fence.json", dump({"multipart": [
    {"apply": {"model": "deeperdarker:block/bloom_fence_post"}},
    {"apply": {"model": "deeperdarker:block/bloom_fence_side", "uvlock": True, "y": 90}, "when": {"east": "true"}},
    {"apply": {"model": "deeperdarker:block/bloom_fence_side", "uvlock": True, "y": 180}, "when": {"south": "true"}},
    {"apply": {"model": "deeperdarker:block/bloom_fence_side", "uvlock": True, "y": 270}, "when": {"west": "true"}},
    {"apply": {"model": "deeperdarker:block/bloom_fence_side", "uvlock": True}, "when": {"north": "true"}},
]}))
put("models/item/bloom_fence.json", dump({"parent": "deeperdarker:block/bloom_fence_post"}))
put("items/bloom_fence.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/bloom_fence"}}))

for block in ("bloom_fence_gate", "bloom_door", "bloom_trapdoor", "bloom_button", "bloom_pressure_plate"):
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cube_all",
        "textures": {"all": "deeperdarker:block/bloom_planks"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block in ("bloom_sign", "bloom_hanging_sign"):
    put(f"models/block/{block}.json", dump({
        "textures": {"particle": "deeperdarker:block/bloom_planks"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({
        "parent": "minecraft:item/generated",
        "textures": {"layer0": "deeperdarker:block/bloom_planks"},
    }))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))
for block, model in (("bloom_wall_sign", "bloom_sign"), ("bloom_wall_hanging_sign", "bloom_hanging_sign")):
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{model}"}}}))

put("models/block/potted_blooming_stem.json", dump({
    "parent": "minecraft:block/flower_pot_cross",
    "textures": {"plant": "deeperdarker:block/blooming_stem"},
}))

# Slice 31: sign editor backgrounds. The wood type a sign declares names
# these sprites (SignEditScreen/HangingSignEditScreen): gui/signs/<wood> for
# a standing/wall sign, gui/hanging_signs/<wood> for a hanging one. The
# vanilla sizes are 24x26 and 16x16. Deterministic placeholder art in the
# planks colours, 0 jar-derived bytes.
def gui_texture(width, height, base, dark):
    rows = []
    for y in range(height):
        row = []
        for x in range(width):
            c = base if (x * 5 + y * 3) % 7 else dark
            row.append((*c, 255))
        rows.append(row)
    return png(width, height, rows)


SIGN_WOODS = {
    "echo": ((110, 96, 86), (78, 66, 58)),
    "bloom": ((182, 134, 138), (140, 96, 104)),
}
for wood, (base, dark) in SIGN_WOODS.items():
    put(f"textures/gui/signs/{wood}.png", gui_texture(24, 26, base, dark))
    put(f"textures/gui/hanging_signs/{wood}.png", gui_texture(16, 16, base, dark))
put("blockstates/potted_blooming_stem.json", dump({"variants": {"": {"model": "deeperdarker:block/potted_blooming_stem"}}}))

# Slice 6: the gloomslate dressed-stone family. Deterministic
# generated placeholder art, 0 jar-derived bytes. Bases are cube_all;
# stairs/slab use the slice-2 vanilla parents; walls are the slice-2
# post/side multipart; the brick fence is the slice-4 fence multipart.
# Variant textures reuse the family colour logic per block file.
DRESSED_FAMILIES = {
    "gloomslate": ("plain", (74, 62, 58), (52, 44, 42)),
    "cobbled_gloomslate": ("cobbled", (90, 78, 72), (60, 52, 48)),
    "polished_gloomslate": ("plain", (98, 88, 82), (78, 70, 66)),
    "gloomslate_bricks": ("bricks", (104, 92, 84), (58, 50, 46)),
    "cut_gloomslate": ("plain", (108, 98, 92), (80, 72, 68)),
    "smooth_gloomslate": ("plain", (118, 108, 102), (90, 84, 80)),
    "gloomslate_tiles": ("bricks", (112, 100, 90), (64, 56, 50)),
    "chiseled_gloomslate": ("bricks", (100, 90, 84), (66, 58, 54)),
}


def dressed_family(block):
    for fam in sorted(DRESSED_FAMILIES, key=len, reverse=True):
        if block == fam or block.startswith(fam + "_"):
            return fam
    if block.startswith("gloomslate_brick_"):
        return "gloomslate_bricks"
    return "gloomslate"


def dressed_texture(block):
    kind, base, dark = DRESSED_FAMILIES[dressed_family(block)]
    put(f"textures/block/{block}.png", texture(kind, base, dark))


for block in ("cut_gloomslate", "smooth_gloomslate", "gloomslate_tiles",
              "chiseled_gloomslate"):
    dressed_texture(block)
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cube_all",
        "textures": {"all": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

DRESSED_STAIRS = [
    "gloomslate_stairs", "cobbled_gloomslate_stairs",
    "polished_gloomslate_stairs", "gloomslate_brick_stairs",
    "cut_gloomslate_stairs", "smooth_gloomslate_stairs",
    "gloomslate_tile_stairs",
]
DRESSED_SLABS = [
    "gloomslate_slab", "cobbled_gloomslate_slab", "polished_gloomslate_slab",
    "gloomslate_brick_slab", "cut_gloomslate_slab",
    "smooth_gloomslate_slab", "gloomslate_tile_slab",
]
DRESSED_WALLS = [
    "gloomslate_wall", "cobbled_gloomslate_wall", "polished_gloomslate_wall",
    "gloomslate_brick_wall", "cut_gloomslate_wall",
    "smooth_gloomslate_wall", "gloomslate_tile_wall",
]
for block in DRESSED_STAIRS:
    dressed_texture(block)
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/stairs",
        "textures": {"bottom": f"deeperdarker:block/{block}", "side": f"deeperdarker:block/{block}", "top": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block in DRESSED_SLABS:
    dressed_texture(block)
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/slab",
        "textures": {"bottom": f"deeperdarker:block/{block}", "side": f"deeperdarker:block/{block}", "top": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block in DRESSED_WALLS:
    dressed_texture(block)
    for suffix, tmpl in (("post", "template_wall_post"), ("side", "template_wall_side"), ("side_tall", "template_wall_side_tall")):
        put(f"models/block/{block}_{suffix}.json", dump({
            "parent": f"minecraft:block/{tmpl}",
            "textures": {"wall": f"deeperdarker:block/{block}"},
        }))
    put(f"blockstates/{block}.json", dump({"multipart": [
        {"apply": {"model": f"deeperdarker:block/{block}_post"}, "when": {"up": "true"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 90}, "when": {"east": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 180}, "when": {"south": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 270}, "when": {"west": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True}, "when": {"north": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 90}, "when": {"east": "tall"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 180}, "when": {"south": "tall"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 270}, "when": {"west": "tall"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True}, "when": {"north": "tall"}},
    ]}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}_post"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

block = "gloomslate_brick_fence"
dressed_texture(block)
for suffix, tmpl in (("post", "fence_post"), ("side", "fence_side"), ("side_tall", "fence_side")):
    put(f"models/block/{block}_{suffix}.json", dump({
        "parent": f"minecraft:block/{tmpl}",
        "textures": {"texture": f"deeperdarker:block/{block}", "particle": f"deeperdarker:block/{block}"},
    }))
put(f"blockstates/{block}.json", dump({"multipart": [
    {"apply": {"model": f"deeperdarker:block/{block}_post"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 90}, "when": {"east": "true"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 180}, "when": {"south": "true"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 270}, "when": {"west": "true"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True}, "when": {"north": "true"}},
]}))
put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}_post"}))
put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

# Slice 7: the gloomslate ore line. Deterministic generated
# placeholder art, 0 jar-derived bytes. Ores are cube_all in the
# gloomslate base with the mineral colour as the speckle-dark;
# enriched bricks reuse the bricks pattern; the light is a bright
# cube; the pot is a cube_all terracotta placeholder on the
# decorated_pot template (the slice-2 ancient_vase precedent).
ORELINE_COLOURS = {
    "gloomslate_coal_ore": ((30, 30, 32), (18, 18, 20)),
    "gloomslate_copper_ore": ((74, 62, 58), (168, 104, 78)),
    "gloomslate_gold_ore": ((74, 62, 58), (214, 176, 84)),
    "gloomslate_iron_ore": ((74, 62, 58), (186, 160, 146)),
    "gloomslate_lapis_ore": ((74, 62, 58), (52, 84, 186)),
    "gloomslate_redstone_ore": ((74, 62, 58), (204, 48, 36)),
    "gloomslate_diamond_ore": ((74, 62, 58), (116, 214, 202)),
    "gloomslate_emerald_ore": ((74, 62, 58), (64, 196, 94)),
    "enriched_gloomslate_bricks": ((116, 104, 94), (70, 150, 120)),
    "gloomslate_light": ((206, 176, 124), (150, 178, 138)),
    "gloomslate_pot": ((142, 92, 70), (102, 62, 48)),
}
for block, (base, dark) in ORELINE_COLOURS.items():
    kind = "bricks" if block == "enriched_gloomslate_bricks" else "cobbled" if block.endswith("_ore") else "plain"
    put(f"textures/block/{block}.png", texture(kind, base, dark))
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cube_all",
        "textures": {"all": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

# Slice 8: the sculk-stone variants + sculk ores. Deterministic
# generated placeholder art, 0 jar-derived bytes. Variant textures
# reuse the slice-2 sculk family colours; stairs/slab use the vanilla
# parents; walls are the slice-2/6 post/side multipart; ores are
# cube_all in the sculk_stone base with the mineral colour dark.
SCULKVAR_FAMILIES = {
    "sculk_stone": ("plain", (58, 66, 70), (36, 42, 46)),
    "cobbled_sculk_stone": ("cobbled", (74, 82, 86), (48, 54, 58)),
    "polished_sculk_stone": ("plain", (88, 96, 100), (64, 70, 74)),
    "sculk_stone_bricks": ("bricks", (96, 104, 108), (56, 62, 66)),
    "sculk_stone_tiles": ("plain", (104, 112, 116), (62, 68, 72)),
    "cut_sculk_stone": ("plain", (118, 126, 130), (90, 96, 100)),
}


def sculkvar_family(block):
    if block.startswith("cobbled_sculk_stone"):
        return "cobbled_sculk_stone"
    if block.startswith("polished_sculk_stone"):
        return "polished_sculk_stone"
    if block.startswith("sculk_stone_brick"):
        return "sculk_stone_bricks"
    if block.startswith("sculk_stone_tile"):
        return "sculk_stone_tiles"
    if block.startswith("cut_sculk_stone"):
        return "cut_sculk_stone"
    return "sculk_stone"


def sculkvar_texture(block):
    kind, base, dark = SCULKVAR_FAMILIES[sculkvar_family(block)]
    put(f"textures/block/{block}.png", texture(kind, base, dark))


for block in (
    "sculk_stone_stairs", "cobbled_sculk_stone_stairs",
    "polished_sculk_stone_stairs", "sculk_stone_brick_stairs",
    "cut_sculk_stone_stairs",
):
    sculkvar_texture(block)
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/stairs",
        "textures": {"bottom": f"deeperdarker:block/{block}", "side": f"deeperdarker:block/{block}", "top": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block in (
    "sculk_stone_slab", "cobbled_sculk_stone_slab",
    "polished_sculk_stone_slab", "sculk_stone_brick_slab",
    "cut_sculk_stone_slab",
):
    sculkvar_texture(block)
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/slab",
        "textures": {"bottom": f"deeperdarker:block/{block}", "side": f"deeperdarker:block/{block}", "top": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

for block in (
    "sculk_stone_wall", "cobbled_sculk_stone_wall",
    "polished_sculk_stone_wall", "sculk_stone_brick_wall",
    "sculk_stone_tile_wall",
):
    sculkvar_texture(block)
    for suffix, tmpl in (("post", "template_wall_post"), ("side", "template_wall_side"), ("side_tall", "template_wall_side_tall")):
        put(f"models/block/{block}_{suffix}.json", dump({
            "parent": f"minecraft:block/{tmpl}",
            "textures": {"wall": f"deeperdarker:block/{block}"},
        }))
    put(f"blockstates/{block}.json", dump({"multipart": [
        {"apply": {"model": f"deeperdarker:block/{block}_post"}, "when": {"up": "true"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 90}, "when": {"east": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 180}, "when": {"south": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 270}, "when": {"west": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True}, "when": {"north": "low"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 90}, "when": {"east": "tall"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 180}, "when": {"south": "tall"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 270}, "when": {"west": "tall"}},
        {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True}, "when": {"north": "tall"}},
    ]}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}_post"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

SCULKVAR_ORE_COLOURS = {
    "sculk_stone_coal_ore": ((58, 66, 70), (35, 35, 38)),
    "sculk_stone_emerald_ore": ((58, 66, 70), (64, 196, 94)),
    "sculk_stone_lapis_ore": ((58, 66, 70), (52, 84, 186)),
    "sculk_stone_redstone_ore": ((58, 66, 70), (204, 48, 36)),
}
for block, (base, dark) in SCULKVAR_ORE_COLOURS.items():
    put(f"textures/block/{block}.png", texture("cobbled", base, dark))
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cube_all",
        "textures": {"all": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

# Slice 9: the sculk grime line. Deterministic generated placeholder
# art, 0 jar-derived bytes. The base is a cube_all in the grime-ball
# colours (slice 3), the bricks base a cube_all in the grime-brick
# colours; stairs/slab use the vanilla parents; the wall is the
# slice-2/6/8 post/side multipart. Spellings are jar-exact: plural
# `sculk_grime_bricks` base, singular-brick variants.
GRIME_BASE = ("cobbled", (96, 104, 92), (60, 66, 56))
GRIME_BRICK = ("bricks", (110, 116, 100), (70, 76, 64))
put("textures/block/sculk_grime.png", texture(*GRIME_BASE))
put("models/block/sculk_grime.json", dump({
    "parent": "minecraft:block/cube_all",
    "textures": {"all": "deeperdarker:block/sculk_grime"},
}))
put("blockstates/sculk_grime.json", dump({"variants": {"": {"model": "deeperdarker:block/sculk_grime"}}}))
put("models/item/sculk_grime.json", dump({"parent": "deeperdarker:block/sculk_grime"}))
put("items/sculk_grime.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/sculk_grime"}}))

put("textures/block/sculk_grime_bricks.png", texture(*GRIME_BRICK))
put("models/block/sculk_grime_bricks.json", dump({
    "parent": "minecraft:block/cube_all",
    "textures": {"all": "deeperdarker:block/sculk_grime_bricks"},
}))
put("blockstates/sculk_grime_bricks.json", dump({"variants": {"": {"model": "deeperdarker:block/sculk_grime_bricks"}}}))
put("models/item/sculk_grime_bricks.json", dump({"parent": "deeperdarker:block/sculk_grime_bricks"}))
put("items/sculk_grime_bricks.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/sculk_grime_bricks"}}))

for block, parent in (("sculk_grime_brick_stairs", "stairs"), ("sculk_grime_brick_slab", "slab")):
    put(f"textures/block/{block}.png", texture(*GRIME_BRICK))
    put(f"models/block/{block}.json", dump({
        "parent": f"minecraft:block/{parent}",
        "textures": {"bottom": f"deeperdarker:block/{block}", "side": f"deeperdarker:block/{block}", "top": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

block = "sculk_grime_brick_wall"
put(f"textures/block/{block}.png", texture(*GRIME_BRICK))
for suffix, tmpl in (("post", "template_wall_post"), ("side", "template_wall_side"), ("side_tall", "template_wall_side_tall")):
    put(f"models/block/{block}_{suffix}.json", dump({
        "parent": f"minecraft:block/{tmpl}",
        "textures": {"wall": f"deeperdarker:block/{block}"},
    }))
put(f"blockstates/{block}.json", dump({"multipart": [
    {"apply": {"model": f"deeperdarker:block/{block}_post"}, "when": {"up": "true"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 90}, "when": {"east": "low"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 180}, "when": {"south": "low"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True, "y": 270}, "when": {"west": "low"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side", "uvlock": True}, "when": {"north": "low"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 90}, "when": {"east": "tall"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 180}, "when": {"south": "tall"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True, "y": 270}, "when": {"west": "tall"}},
    {"apply": {"model": f"deeperdarker:block/{block}_side_tall", "uvlock": True}, "when": {"north": "tall"}},
]}))
put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}_post"}))
put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

# Slice 10: the glowing vegetation set. Deterministic generated
# placeholder art, 0 jar-derived bytes. All six forms are cross
# models like the slice-2 sculk vines/tendrils; bloom_berries is a
# plain generated item (the vines-plant berries loot drop).
GLOWING_COLOURS = {
    "glowing_flowers": ((120, 220, 200), (70, 160, 140)),
    "glowing_grass": ((80, 200, 160), (40, 140, 110)),
    "glowing_roots": ((90, 180, 170), (50, 120, 110)),
    "glowing_roots_plant": ((70, 150, 140), (40, 100, 95)),
    "glowing_vines": ((100, 210, 180), (60, 150, 120)),
    "glowing_vines_plant": ((85, 190, 150), (50, 130, 105)),
}
for block, (base, dark) in GLOWING_COLOURS.items():
    put(f"textures/block/{block}.png", texture("portal", base, dark))
    put(f"models/block/{block}.json", dump({
        "parent": "minecraft:block/cross",
        "textures": {"cross": f"deeperdarker:block/{block}"},
    }))
    put(f"blockstates/{block}.json", dump({"variants": {"": {"model": f"deeperdarker:block/{block}"}}}))
    put(f"models/item/{block}.json", dump({"parent": f"deeperdarker:block/{block}"}))
    put(f"items/{block}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{block}"}}))

put("textures/item/bloom_berries.png", texture("heart", (150, 90, 170), (100, 55, 120)))
put("items/bloom_berries.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/bloom_berries"}}))
put("models/item/bloom_berries.json", dump({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": "deeperdarker:item/bloom_berries"},
}))

# Slice 11: the lite-block pair. Deterministic generated placeholder
# art, 0 jar-derived bytes. Both blocks are cube_all in their own
# textures (the bordered form in the bricks pattern); lite is a
# plain generated item (the lite_block compression ingredient and
# the enriched-bricks loot drop).
put("textures/block/lite_block.png", texture("plain", (110, 200, 195), (64, 150, 145)))
put("models/block/lite_block.json", dump({
    "parent": "minecraft:block/cube_all",
    "textures": {"all": "deeperdarker:block/lite_block"},
}))
put("blockstates/lite_block.json", dump({"variants": {"": {"model": "deeperdarker:block/lite_block"}}}))
put("models/item/lite_block.json", dump({"parent": "deeperdarker:block/lite_block"}))
put("items/lite_block.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/lite_block"}}))

put("textures/block/bordered_lite_block.png", texture("bricks", (74, 88, 90), (44, 54, 56)))
put("models/block/bordered_lite_block.json", dump({
    "parent": "minecraft:block/cube_all",
    "textures": {"all": "deeperdarker:block/bordered_lite_block"},
}))
put("blockstates/bordered_lite_block.json", dump({"variants": {"": {"model": "deeperdarker:block/bordered_lite_block"}}}))
put("models/item/bordered_lite_block.json", dump({"parent": "deeperdarker:block/bordered_lite_block"}))
put("items/bordered_lite_block.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/bordered_lite_block"}}))

put("textures/item/lite.png", texture("heart", (110, 210, 205), (70, 170, 165)))
put("items/lite.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/lite"}}))
put("models/item/lite.json", dump({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": "deeperdarker:item/lite"},
}))

# Slice 12: gloomy_sculk + soundproof_glass. Deterministic generated
# placeholder art, 0 jar-derived bytes. Both are cube_all in their
# own textures; the soundproof texture is force_translucent like
# the prepared vanilla glass model (the jar model's render_type).
put("textures/block/gloomy_sculk.png", texture("cobbled", (44, 62, 66), (26, 38, 42)))
put("models/block/gloomy_sculk.json", dump({
    "parent": "minecraft:block/cube_all",
    "textures": {"all": "deeperdarker:block/gloomy_sculk"},
}))
put("blockstates/gloomy_sculk.json", dump({"variants": {"": {"model": "deeperdarker:block/gloomy_sculk"}}}))
put("models/item/gloomy_sculk.json", dump({"parent": "deeperdarker:block/gloomy_sculk"}))
put("items/gloomy_sculk.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/gloomy_sculk"}}))

put("textures/block/soundproof_glass.png", texture("plain", (172, 196, 198), (120, 148, 152)))
put("models/block/soundproof_glass.json", dump({
    "parent": "minecraft:block/cube_all",
    "textures": {"all": {"force_translucent": True, "sprite": "deeperdarker:block/soundproof_glass"}},
}))
put("blockstates/soundproof_glass.json", dump({"variants": {"": {"model": "deeperdarker:block/soundproof_glass"}}}))
put("models/item/soundproof_glass.json", dump({"parent": "deeperdarker:block/soundproof_glass"}))
put("items/soundproof_glass.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/soundproof_glass"}}))

# Slice 13: gloomy_grass + ice_lily. Deterministic generated
# placeholder art, 0 jar-derived bytes. gloomy_grass is a cross
# model in its own dark texture; ice_lily is a generated pad model
# (one flat element) with a flower form adding two crossed planes,
# selected by the has_flower state the declaration carries.
put("textures/block/gloomy_grass.png", texture("portal", (52, 84, 66), (30, 54, 42)))
put("models/block/gloomy_grass.json", dump({
    "parent": "minecraft:block/cross",
    "textures": {"cross": "deeperdarker:block/gloomy_grass"},
}))
put("blockstates/gloomy_grass.json", dump({"variants": {"": {"model": "deeperdarker:block/gloomy_grass"}}}))
put("models/item/gloomy_grass.json", dump({"parent": "deeperdarker:block/gloomy_grass"}))
put("items/gloomy_grass.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/gloomy_grass"}}))

put("textures/block/ice_lily.png", texture("cobbled", (150, 200, 210), (100, 150, 165)))
put("textures/block/ice_lily_flower.png", texture("heart", (190, 225, 220), (130, 170, 180)))
put("models/block/ice_lily_flowerless.json", dump({
    "textures": {"pad": "deeperdarker:block/ice_lily"},
    "elements": [{"from": [0, 0, 0], "to": [16, 2, 16], "faces": {
        f: {"texture": "#pad"} for f in ("north", "south", "east", "west", "up", "down")}}],
}))
put("models/block/ice_lily.json", dump({
    "textures": {"pad": "deeperdarker:block/ice_lily",
                 "flower": "deeperdarker:block/ice_lily_flower"},
    "elements": [
        {"from": [0, 0, 0], "to": [16, 2, 16], "faces": {
            f: {"texture": "#pad"} for f in ("north", "south", "east", "west", "up", "down")}},
        {"from": [0, 2, 7], "to": [16, 16, 9], "faces": {
            f: {"texture": "#flower"} for f in ("north", "south", "east", "west", "up", "down")}},
        {"from": [7, 2, 0], "to": [9, 16, 16], "faces": {
            f: {"texture": "#flower"} for f in ("north", "south", "east", "west", "up", "down")}},
    ],
}))
put("blockstates/ice_lily.json", dump({"variants": {
    "has_flower=false": {"model": "deeperdarker:block/ice_lily_flowerless"},
    "has_flower=true": {"model": "deeperdarker:block/ice_lily"},
}}))
put("models/item/ice_lily.json", dump({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": "deeperdarker:block/ice_lily"},
}))
put("items/ice_lily.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/ice_lily"}}))

# Slice 14: gloomy_cactus + lily_flower. Deterministic generated
# placeholder art, 0 jar-derived bytes. gloomy_cactus is a cube_all
# in its own dark-green texture (the jar's custom 14-high column
# model rides the cactus template's shapes instead; deviation
# recorded); lily_flower is a cross model in its own pale texture
# (the jar's cross parent), with the jar's generated item model.
put("textures/block/gloomy_cactus.png", texture("cobbled", (62, 112, 72), (38, 72, 46)))
put("models/block/gloomy_cactus.json", dump({
    "parent": "minecraft:block/cube_all",
    "textures": {"all": "deeperdarker:block/gloomy_cactus"},
}))
put("blockstates/gloomy_cactus.json", dump({"variants": {"": {"model": "deeperdarker:block/gloomy_cactus"}}}))
put("models/item/gloomy_cactus.json", dump({"parent": "deeperdarker:block/gloomy_cactus"}))
put("items/gloomy_cactus.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/gloomy_cactus"}}))

put("textures/block/lily_flower.png", texture("portal", (205, 225, 200), (140, 175, 150)))
put("models/block/lily_flower.json", dump({
    "parent": "minecraft:block/cross",
    "textures": {"cross": "deeperdarker:block/lily_flower"},
}))
put("blockstates/lily_flower.json", dump({"variants": {"": {"model": "deeperdarker:block/lily_flower"}}}))
put("models/item/lily_flower.json", dump({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": "deeperdarker:block/lily_flower"},
}))
put("items/lily_flower.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/lily_flower"}}))

# Slice 15: gloomy_geyser + infested_sculk + porous_sculk_gleam.
# Deterministic generated placeholder art, 0 jar-derived bytes.
# gloomy_geyser is a cube_top in its own top texture (its side
# rides the generated gloomy_sculk texture, like the jar model's
# side texture); infested_sculk is a cube_all in its own dark
# texture (the jar's sculk model is measured, not carried);
# porous_sculk_gleam is seven cube_column models (end texture the
# generated sculk_gleam, sides its own per-gel_level textures),
# selected by the gel_level state the declaration carries.
put("textures/block/gloomy_geyser.png", texture("portal", (58, 96, 84), (34, 62, 54)))
put("models/block/gloomy_geyser.json", dump({
    "parent": "minecraft:block/cube_top",
    "textures": {"side": "deeperdarker:block/gloomy_sculk",
                 "top": "deeperdarker:block/gloomy_geyser"},
}))
put("blockstates/gloomy_geyser.json", dump({"variants": {"": {"model": "deeperdarker:block/gloomy_geyser"}}}))
put("models/item/gloomy_geyser.json", dump({"parent": "deeperdarker:block/gloomy_geyser"}))
put("items/gloomy_geyser.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/gloomy_geyser"}}))

put("textures/block/infested_sculk.png", texture("cobbled", (40, 58, 60), (58, 44, 34)))
put("models/block/infested_sculk.json", dump({
    "parent": "minecraft:block/cube_all",
    "textures": {"all": "deeperdarker:block/infested_sculk"},
}))
put("blockstates/infested_sculk.json", dump({"variants": {"": {"model": "deeperdarker:block/infested_sculk"}}}))
put("models/item/infested_sculk.json", dump({"parent": "deeperdarker:block/infested_sculk"}))
put("items/infested_sculk.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/infested_sculk"}}))

def _porous_colours(level):
    # Dark sculk base warming toward the gleam gel colour as the
    # gel level rises (generated colours, no jar sampling).
    base = (44, 62, 66)
    gel = (120, 180, 150)
    return tuple(base[i] + (gel[i] - base[i]) * level // 6 for i in range(3))

for _level in range(7):
    _base = _porous_colours(_level)
    _dark = tuple(c * 3 // 5 for c in _base)
    put(f"textures/block/porous_sculk_gleam_{_level}.png", texture("portal", _base, _dark))
    put(f"models/block/porous_sculk_gleam_{_level}.json", dump({
        "parent": "minecraft:block/cube_column",
        "textures": {"end": "deeperdarker:block/sculk_gleam",
                     "side": f"deeperdarker:block/porous_sculk_gleam_{_level}"},
    }))
put("blockstates/porous_sculk_gleam.json", dump({"variants": {
    f"gel_level={level}": {"model": f"deeperdarker:block/porous_sculk_gleam_{level}"}
    for level in range(7)
}}))
put("models/item/porous_sculk_gleam.json", dump({"parent": "deeperdarker:block/porous_sculk_gleam_0"}))
put("items/porous_sculk_gleam.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/porous_sculk_gleam"}}))

# Slice 16: sculk_jaw. Deterministic generated placeholder art,
# 0 jar-derived bytes. Two cube_top models (side texture shared,
# top texture per biting value, like the jar's model pair),
# selected by the declaration's biting state; can_bite shares
# the model per biting value (the jar's variants key on biting
# only, expanded here to the declaration's full state set).
put("textures/block/sculk_jaw_side.png", texture("portal", (44, 62, 66), (28, 40, 44)))
put("textures/block/sculk_jaw.png", texture("portal", (58, 96, 84), (34, 62, 54)))
put("textures/block/sculk_jaw_biting.png", texture("portal", (120, 180, 150), (76, 130, 102)))
put("models/block/sculk_jaw.json", dump({
    "parent": "minecraft:block/cube_top",
    "textures": {"side": "deeperdarker:block/sculk_jaw_side",
                 "top": "deeperdarker:block/sculk_jaw"},
}))
put("models/block/sculk_jaw_biting.json", dump({
    "parent": "minecraft:block/cube_top",
    "textures": {"side": "deeperdarker:block/sculk_jaw_side",
                 "top": "deeperdarker:block/sculk_jaw_biting"},
}))
put("blockstates/sculk_jaw.json", dump({"variants": {
    "biting=false,can_bite=false": {"model": "deeperdarker:block/sculk_jaw"},
    "biting=false,can_bite=true": {"model": "deeperdarker:block/sculk_jaw"},
    "biting=true,can_bite=false": {"model": "deeperdarker:block/sculk_jaw_biting"},
    "biting=true,can_bite=true": {"model": "deeperdarker:block/sculk_jaw_biting"},
}}))
put("models/item/sculk_jaw.json", dump({"parent": "deeperdarker:block/sculk_jaw"}))
put("items/sculk_jaw.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/sculk_jaw"}}))

# Gleam gel item (3x3 -> gleam_gel_block recipe ingredient).
put("textures/item/gleam_gel.png", texture("heart", (120, 180, 150), (76, 130, 102)))
put("items/gleam_gel.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/gleam_gel"}}))
put("models/item/gleam_gel.json", dump({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": "deeperdarker:item/gleam_gel"},
}))


# Slice 22: the warden/resonarium gear family. Deterministic generated
# placeholder art, 0 jar-derived bytes. Armor and tools get one item
# texture/model each (tools use the handheld parent), and each armor
# material gets one equipment asset with its humanoid and leggings layer
# textures (the shape the pin's EquipmentAssetManager reads at
# assets/<ns>/equipment/<id>.json -> textures/entity/equipment/<kind>/).
GEAR_COLOURS = {}
for _piece in ("helmet", "chestplate", "leggings", "boots", "sword", "axe", "pickaxe", "shovel", "hoe"):
    GEAR_COLOURS[f"warden_{_piece}"] = ((44, 56, 72), (22, 30, 40))
    GEAR_COLOURS[f"resonarium_{_piece}"] = ((62, 152, 172), (34, 92, 106))
GEAR_COLOURS.update({
    "reinforced_echo_shard": ((64, 150, 160), (36, 92, 100)),
    "resonarium": ((70, 170, 190), (40, 104, 120)),
    "resonarium_plate": ((86, 150, 170), (52, 96, 112)),
    "soul_elytra": ((90, 110, 200), (52, 64, 140)),
    "sonorous_staff": ((60, 140, 150), (34, 88, 96)),
    "ancient_compass": ((150, 140, 90), (100, 92, 52)),
})
_GEAR_TOOLS = {f"{m}_{p}" for m in ("warden", "resonarium")
               for p in ("sword", "axe", "pickaxe", "shovel", "hoe")}
for _item, (_base, _dark) in GEAR_COLOURS.items():
    put(f"textures/item/{_item}.png", texture("heart", _base, _dark))
    put(f"items/{_item}.json", dump({"model": {"type": "minecraft:model", "model": f"deeperdarker:item/{_item}"}}))
    put(f"models/item/{_item}.json", dump({
        "parent": "minecraft:item/handheld" if _item in _GEAR_TOOLS else "minecraft:item/generated",
        "textures": {"layer0": f"deeperdarker:item/{_item}"},
    }))


def armor_texture(base, dark):
    """A 64x32 humanoid armor layer: flat generated colours, no jar sampling."""
    rows = []
    for y in range(32):
        row = []
        for x in range(64):
            c = dark if (x // 2 + y // 2) % 4 == 0 else base
            row.append((*c, 255))
        rows.append(row)
    return png(64, 32, rows)


for _material, (_base, _dark) in (("warden", ((44, 56, 72), (22, 30, 40))),
                                  ("resonarium", ((62, 152, 172), (34, 92, 106)))):
    put(f"equipment/{_material}.json", dump({"layers": {
        "humanoid": [{"texture": f"deeperdarker:{_material}"}],
        "humanoid_leggings": [{"texture": f"deeperdarker:{_material}"}],
    }}))
    put(f"textures/entity/equipment/humanoid/{_material}.png", armor_texture(_base, _dark))
    put(f"textures/entity/equipment/humanoid_leggings/{_material}.png", armor_texture(_base, _dark))


# Slice 38: the sculk_affinity effect icon (18x18, generated, colour 0x00ffd0).
_effect_rows = []
for _y in range(18):
    _row = []
    for _x in range(18):
        _c = (0, 255, 208) if (_x - 8) ** 2 + (_y - 8) ** 2 <= 64 else (0, 80, 66)
        _row.append((*_c, 255))
    _effect_rows.append(_row)
put("textures/mob_effect/sculk_affinity.png", png(18, 18, _effect_rows))


def main():
    check = "--check" in sys.argv
    bad = []
    for rel, data in sorted(FILES.items()):
        path = ASSETS / rel
        if check:
            if not path.exists() or path.read_bytes() != data:
                bad.append(rel)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    if check:
        print(f"gen_assets --check: {len(FILES)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"generated {len(FILES)} files under {ASSETS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
