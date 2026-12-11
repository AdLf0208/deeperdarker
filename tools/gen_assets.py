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
