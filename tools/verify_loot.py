#!/usr/bin/env python3
"""Verify the carried temple chest loot against the jar, independently
of the carry script: every ported table's pools/entries/weights match
the jar's (26.3 shape applied here separately), the blocked catalysis
entry is the only omission, every deeperdarker id the tables roll is
declared in this port (horizon/item or horizon/block), and every
vanilla id exists in the prepared 26.3 resources.

Run from the port root:  python3 tools/verify_loot.py
Exit 0 = all checks pass.
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")
TABLES = [
    "ancient_temple_apex",
    "ancient_temple_basement",
    "ancient_temple_fountain",
    "ancient_temple_secret",
    "ancient_temple_storage",
]
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
    return cond


def entries_of(table):
    out = []
    for p in table.get("pools", []):
        for e in p.get("entries", []):
            out.append(e)
    return out


def jar_expected(z, name):
    """(name, weight, [function types]) per jar entry, catalysis skipped."""
    data = json.loads(z.read(f"data/deeperdarker/loot_table/chests/{name}.json"))
    rows = []
    for e in entries_of(data):
        fns = e.get("functions", [])
        if any(f.get("options") == "deeperdarker:catalysis" for f in fns):
            continue
        rows.append(
            (
                e.get("name"),
                e.get("weight", 1),
                [f.get("function") for f in fns],
            )
        )
    return data, rows


def port_rows(table):
    rows = []
    for e in entries_of(table):
        mod = e.get("modifier")
        if mod is None:
            fns = []
        elif isinstance(mod, list):
            fns = [m.get("type") for m in mod]
        else:
            fns = [mod.get("type")]
        rows.append((e.get("name"), e.get("weight", 1), fns))
    return rows


def declared_deeperdarker_ids():
    ids = set()
    for sub in ("item", "block"):
        d = ROOT / "data" / "deeperdarker" / "horizon" / sub
        for f in d.glob("*.json"):
            ids.add(f"deeperdarker:{f.stem}")
    return ids


def vanilla_exists(item_id):
    name = item_id.split(":", 1)[1]
    for rel in (
        f"assets/minecraft/items/{name}.json",
        f"assets/minecraft/models/item/{name}.json",
        f"assets/minecraft/blockstates/{name}.json",
    ):
        if (RES / rel).exists():
            return True
    return False


def main():
    z = zipfile.ZipFile(JAR)
    declared = declared_deeperdarker_ids()
    union = set()
    for t in TABLES:
        _, expected = jar_expected(z, t)
        path = ROOT / "data" / "deeperdarker" / "loot_table" / "chests" / f"{t}.json"
        if not check(path.exists(), f"{t}: carried table missing"):
            continue
        port = json.loads(path.read_text())
        check(port.get("type") == "minecraft:chest", f"{t}: type is not chest")
        got = port_rows(port)
        check(
            got == expected,
            f"{t}: entries differ from jar\n  port={got}\n  jar ={expected}",
        )
        jar_data = json.loads(z.read(f"data/deeperdarker/loot_table/chests/{t}.json"))
        check(
            len(port.get("pools", [])) == len(jar_data.get("pools", [])),
            f"{t}: pool count differs",
        )
        for p_port, p_jar in zip(port.get("pools", []), jar_data.get("pools", [])):
            check(
                p_port.get("rolls") in (p_jar.get("rolls"), int(p_jar.get("rolls")))
                if isinstance(p_jar.get("rolls"), (int, float))
                else p_port.get("rolls") == p_jar.get("rolls"),
                f"{t}: pool rolls differ ({p_port.get('rolls')} vs {p_jar.get('rolls')})",
            )
        for name, _, _ in got:
            if name:
                union.add(name)
    # Census: deeperdarker ids declared, vanilla ids real in 26.3.
    for item_id in sorted(union):
        if item_id.startswith("deeperdarker:"):
            check(item_id in declared, f"{item_id} rolled but not declared")
        elif item_id.startswith("minecraft:"):
            check(vanilla_exists(item_id), f"{item_id} not in prepared 26.3 resources")
    dd = sorted(u for u in union if u.startswith("deeperdarker:"))
    check(len(dd) == 12, f"deeperdarker union is {len(dd)}, expected 12: {dd}")
    # Blocked entry: absent from the carried basement table.
    basement = (
        ROOT
        / "data"
        / "deeperdarker"
        / "loot_table"
        / "chests"
        / "ancient_temple_basement.json"
    )
    if basement.exists():
        text = basement.read_text()
        check("catalysis" not in text, "blocked catalysis entry leaked into basement table")
    # echo_log self-drop.
    elog = ROOT / "data" / "deeperdarker" / "loot_table" / "blocks" / "echo_log.json"
    check(elog.exists(), "echo_log block loot missing")
    if FAIL:
        print("verify_loot FAIL:")
        for f in FAIL:
            print(f" - {f}")
        return 1
    print(
        f"verify_loot OK: 5 tables, union {len(union)} ids "
        f"({len(dd)} deeperdarker declared, {len(union) - len(dd)} vanilla in 26.3), "
        "catalysis entry omitted"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
