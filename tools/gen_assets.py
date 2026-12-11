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
    "grime_ball": ((96, 104, 92), (60, 66, 56)),
    "grime_brick": ((110, 116, 100), (70, 76, 64)),
    "resonarium_upgrade_smithing_template": ((70, 150, 170), (40, 96, 110)),
    "sculk_bone": ((196, 198, 188), (150, 152, 140)),
    "sculk_transmitter": ((52, 140, 150), (32, 88, 96)),
    "soul_crystal": ((120, 170, 210), (74, 116, 152)),
    "soul_dust": ((168, 150, 120), (120, 104, 80)),
    "warden_carapace": ((44, 48, 58), (24, 26, 34)),
    "warden_upgrade_smithing_template": ((150, 70, 90), (96, 40, 58)),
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

# Gleam gel item (3x3 -> gleam_gel_block recipe ingredient).
put("textures/item/gleam_gel.png", texture("heart", (120, 180, 150), (76, 130, 102)))
put("items/gleam_gel.json", dump({"model": {"type": "minecraft:model", "model": "deeperdarker:item/gleam_gel"}}))
put("models/item/gleam_gel.json", dump({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": "deeperdarker:item/gleam_gel"},
}))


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
