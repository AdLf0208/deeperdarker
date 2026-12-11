#!/usr/bin/env python3
"""Carry the five ancient_temple chest loot tables from the jar into
this port, transformed to the 26.3 loot shape.

Source: `data/deeperdarker/loot_table/chests/ancient_temple_*.json`
in the 1.4.1 jar (the ids the temple templates' chest block
entities name are `deeperdarker:chests/ancient_temple_*`).

Transform (1.21.1 -> 26.3, mirroring vanilla's own 26.3 tables):
- entry `functions` list -> `modifier` (one object for a single
  function, an array for several), renaming `function` -> `type`;
- `"add": false` fields dropped (the 26.3 set_count/set_damage
  default; the pin reads the field, vanilla 26.3 files omit it);
- `bonus_rolls: 0.0` and `quality: 0` dropped (zero defaults);
- integral floats become ints (rolls/counts/weights), fractional
  damage ranges stay floats;
- the one blocked entry is omitted: the basement table's weight-1
  book with `enchant_randomly` options `deeperdarker:catalysis`
  (blocked(deeperdarker:catalysis) — its effect type is Java code).

Also writes echo_log's self-drop block loot table (26.3 singular
`condition` shape). Everything else (pools, rolls, entries,
weights, order) is preserved from the jar.

Run from the port root:  python3 tools/carry_loot.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
OUT = ROOT / "data" / "deeperdarker" / "loot_table" / "chests"
TABLES = [
    "ancient_temple_apex",
    "ancient_temple_basement",
    "ancient_temple_fountain",
    "ancient_temple_secret",
    "ancient_temple_storage",
]
BLOCKED_ENTRY = ("ancient_temple_basement", "deeperdarker:catalysis")


def num(v):
    if isinstance(v, float) and v.is_integer():
        return int(v)
    return v


def clean_number_provider(v):
    if isinstance(v, dict):
        return {k: clean_number_provider(x) for k, x in v.items()}
    return num(v)


def transform_function(f):
    out = {"type": f["function"]}
    for k, v in f.items():
        if k == "function":
            continue
        elif k == "add" and v is False:
            continue
        elif k in ("count", "damage", "levels"):
            out[k] = clean_number_provider(v)
        else:
            out[k] = v
    return out


def transform_entry(table, e):
    if e.get("type") == "minecraft:item":
        for f in e.get("functions", []):
            if (
                (table, f.get("options"))
                == BLOCKED_ENTRY
                and f.get("function") == "minecraft:enchant_randomly"
            ):
                return None
    out = {}
    for k, v in e.items():
        if k == "functions":
            mods = [transform_function(f) for f in v]
            out["modifier"] = mods[0] if len(mods) == 1 else mods
        elif k == "quality" and v == 0:
            continue
        elif k == "weight":
            out[k] = num(v)
        else:
            out[k] = v
    return out


def transform_pool(table, p):
    out = {}
    for k, v in p.items():
        if k == "entries":
            out[k] = [
                e
                for e in (transform_entry(table, x) for x in v)
                if e is not None
            ]
        elif k == "bonus_rolls" and v == 0:
            continue
        elif k == "rolls":
            out[k] = clean_number_provider(v)
        else:
            out[k] = v
    return out


def transform_table(name, data):
    return {
        "type": data.get("type", "minecraft:chest"),
        "pools": [transform_pool(name, p) for p in data.get("pools", [])],
    }


def echo_log_loot():
    return {
        "type": "minecraft:block",
        "pools": [
            {
                "rolls": 1,
                "entries": [
                    {
                        "type": "minecraft:item",
                        "condition": {"type": "minecraft:survives_explosion"},
                        "name": "deeperdarker:echo_log",
                    }
                ],
            }
        ],
    }


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def expected_files():
    files = {}
    z = zipfile.ZipFile(JAR)
    for t in TABLES:
        raw = z.read(f"data/deeperdarker/loot_table/chests/{t}.json")
        files[f"{t}.json"] = (dump(transform_table(t, json.loads(raw))), len(raw))
    block_out = ROOT / "data" / "deeperdarker" / "loot_table" / "blocks" / "echo_log.json"
    files["__echo_log_block__"] = (dump(echo_log_loot()), 0)
    return files, block_out


def main():
    check = "--check" in sys.argv
    files, block_out = expected_files()
    bad = []
    jar_bytes = 0
    for rel, (data, raw_len) in sorted(files.items()):
        if rel == "__echo_log_block__":
            path = block_out
        else:
            path = OUT / rel
            jar_bytes += raw_len
        if check:
            if not path.exists() or path.read_bytes() != data:
                bad.append(str(path))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    if check:
        print(
            f"carry_loot --check: {len(files)} files, "
            + ("OK" if not bad else f"MISMATCH {bad}")
        )
        return 1 if bad else 0
    print(f"carried {len(files)} loot tables (jar source {jar_bytes} B as data)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
