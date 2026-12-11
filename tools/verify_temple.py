#!/usr/bin/env python3
"""Verify the carried temple route against the jar, independently of
the carry script: template bytes, pool wiring, the degradation table
(probabilities in jar order, vase rule the one sanctioned rewrite),
26.3 state shapes, and a content declaration for every deeperdarker
block the templates or the processor reference.

Run from the port root:  python3 tools/verify_temple.py
Exit 0 = all checks pass.
"""
import gzip
import json
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
    return cond


def read_nbt(buf):
    pos = [0]

    def u8():
        v = buf[pos[0]]
        pos[0] += 1
        return v

    def take(n):
        v = buf[pos[0]:pos[0] + n]
        pos[0] += n
        return v

    def i16():
        return struct.unpack(">h", take(2))[0]

    def i32():
        return struct.unpack(">i", take(4))[0]

    def i64():
        return struct.unpack(">q", take(8))[0]

    def nm():
        return take(i16()).decode()

    def pay(t):
        if t == 1:
            return struct.unpack(">b", take(1))[0]
        if t == 2:
            return i16()
        if t == 3:
            return i32()
        if t == 4:
            return i64()
        if t == 5:
            return struct.unpack(">f", take(4))[0]
        if t == 6:
            return struct.unpack(">d", take(8))[0]
        if t == 7:
            return take(i32())
        if t == 8:
            return take(i16()).decode()
        if t == 9:
            et = u8()
            n = i32()
            return [] if et == 0 else [pay(et) for _ in range(n)]
        if t == 10:
            d = {}
            while True:
                tt = u8()
                if tt == 0:
                    break
                key = nm()
                d[key] = pay(tt)
            return d
        if t == 11:
            return [i32() for _ in range(i32())]
        if t == 12:
            return [i64() for _ in range(i64())]
        raise ValueError(t)

    u8()
    nm()
    return pay(10)


def load(path):
    return json.loads(path.read_text())


def main():
    z = zipfile.ZipFile(JAR)
    data = ROOT / "data" / "deeperdarker"

    # Templates: byte-verbatim, and collect the deeperdarker palette ids.
    prefix = "data/deeperdarker/structure/ancient_temple/"
    jar_templates = sorted(n for n in z.namelist() if n.startswith(prefix) and n.endswith(".nbt"))
    check(len(jar_templates) == 46, f"jar temple templates {len(jar_templates)} != 46")
    template_ids = set()
    for name in jar_templates:
        carried = data / "structure" / "ancient_temple" / name[len(prefix):]
        check(carried.exists() and carried.read_bytes() == z.read(name),
              f"template not byte-verbatim: {name}")
        root = read_nbt(gzip.decompress(z.read(name)))
        for entry in root["palette"]:
            if entry["Name"].startswith("deeperdarker:"):
                template_ids.add(entry["Name"])
    check(len(template_ids) == 20, f"template deeperdarker ids {len(template_ids)} != 20: {sorted(template_ids)}")

    # Pools, structure, set.
    pools = sorted(data.glob("worldgen/template_pool/ancient_temple/**/*.json"))
    check(len(pools) == 9, f"pool files {len(pools)} != 9")
    elements = 0
    for pool in pools:
        for el in load(pool)["elements"]:
            elements += 1
            loc = el["element"]["location"]
            check(el["element"].get("processors") == "deeperdarker:ancient_temple_degradation",
                  f"{pool.name}: element {loc} does not name the degradation list")
            check((data / "structure" / (loc.split(":", 1)[1] + ".nbt")).exists(),
                  f"{pool.name}: template missing for {loc}")
    check(elements == 46, f"pool elements {elements} != 46")
    structure = load(data / "worldgen" / "structure" / "ancient_temple.json")
    check(structure["type"] == "minecraft:jigsaw", f"structure type {structure.get('type')}")
    check(structure["start_pool"] == "deeperdarker:ancient_temple/basement", "start_pool mismatch")
    load(data / "worldgen" / "structure_set" / "ancient_temples.json")

    # Degradation list vs the jar, rule by rule.
    jar_rules = json.loads(z.read("data/deeperdarker/worldgen/processor_list/ancient_temple_degradation.json"))["processors"][0]["rules"]
    mine = load(data / "worldgen" / "processor_list" / "ancient_temple_degradation.json")
    check(len(mine["processors"]) == 1 and mine["processors"][0]["processor_type"] == "minecraft:rule",
          "processor list is not one minecraft:rule processor")
    rules = mine["processors"][0]["rules"]
    check(len(rules) == len(jar_rules) == 29, f"rules {len(rules)} != 29")
    referenced = set(template_ids)
    for i, (jr, mr) in enumerate(zip(jar_rules, rules)):
        ji, mi = jr["input_predicate"], mr["input_predicate"]
        check(mi.get("probability") == ji.get("probability"), f"rule {i}: probability changed")
        jout, mout = jr["output_state"], mr["output_state"]
        check(mout.get("id") == jout["Name"], f"rule {i}: output {mout} != {jout}")
        check("Name" not in mout and "Properties" not in mout, f"rule {i}: output not upgraded to 26.3 shape")
        if "block_state" in ji:
            check("Name" not in mi.get("block_state", {}) , f"rule {i}: input block_state not upgraded")
        jid = ji.get("block") or ji.get("block_state", {}).get("Name")
        if jid.startswith("deeperdarker:"):
            referenced.add(jid)
        if mout["id"].startswith("deeperdarker:"):
            referenced.add(mout["id"])
        check(mr["location_predicate"]["predicate_type"] == "minecraft:always_true",
              f"rule {i}: location predicate changed")
    vase = [r for r in rules if r["output_state"]["id"] == "minecraft:air"]
    check(len(vase) == 1 and vase[0]["input_predicate"] == {
        "block": "deeperdarker:ancient_vase",
        "predicate_type": "minecraft:random_block_match",
        "probability": 0.25,
    }, f"vase rule rewrite unexpected: {vase}")
    check(len(referenced) == 23, f"referenced deeperdarker blocks {len(referenced)} != 23: {sorted(referenced)}")

    # Declarations + loot + lang for every referenced block.
    decl = data / "horizon" / "block"
    for block_id in sorted(referenced):
        name = block_id.split(":", 1)[1]
        check((decl / f"{name}.json").exists(), f"missing declaration for {block_id}")
        check((data / "loot_table" / "blocks" / f"{name}.json").exists(), f"missing loot for {block_id}")
    lang = load(ROOT / "assets" / "deeperdarker" / "lang" / "en_us.json")
    for block_id in sorted(referenced):
        check(f"block.deeperdarker.{block_id.split(':', 1)[1]}" in lang, f"missing lang for {block_id}")

    # sculk-stone chain intermediates + gleam pair declarations.
    for name in ("cobbled_sculk_stone", "polished_sculk_stone", "gleam_gel_block"):
        check((decl / f"{name}.json").exists(), f"missing declaration for {name}")
    check((data / "horizon" / "item" / "gleam_gel.json").exists(), "missing gleam_gel item declaration")

    # The four carried recipes keep the jar's pattern/result (string ingredients).
    for name, pattern, result, count in (
        ("polished_sculk_stone", ["SS", "SS"], "deeperdarker:polished_sculk_stone", 4),
        ("sculk_stone_bricks", ["SS", "SS"], "deeperdarker:sculk_stone_bricks", 4),
        ("sculk_stone_tiles", ["SS", "SS"], "deeperdarker:sculk_stone_tiles", 4),
        ("gleam_gel_block", ["GGG", "GGG", "GGG"], "deeperdarker:gleam_gel_block", 1),
    ):
        r = load(data / "recipe" / f"{name}.json")
        check(r["pattern"] == pattern and r["result"]["id"] == result and r["result"]["count"] == count
              and all(isinstance(v, str) for v in r["key"].values()), f"recipe {name} mismatch: {r}")

    # Signature guarantee, re-measured from the carried start templates.
    for center, want in (("center_0", 8), ("center_1", 8), ("center_2", 8), ("center_3", 5)):
        root = read_nbt(gzip.decompress((data / "structure" / "ancient_temple" / "basement" / f"{center}.nbt").read_bytes()))
        gleam = sum(1 for b in root["blocks"] if root["palette"][b["state"]]["Name"] == "deeperdarker:sculk_gleam")
        check(gleam == want, f"{center}: gleam {gleam} != {want}")

    if FAIL:
        print(f"verify_temple: {len(FAIL)} FAILURES")
        for f in FAIL:
            print("  FAIL:", f)
        return 1
    print("verify_temple: OK (46 templates byte-verbatim, 9 pools/46 elements, 29 degradation rules jar-ordered, "
          "23 referenced blocks declared, signature gleam 8/8/8/5)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
