#!/usr/bin/env python3
"""Carry the sculk grime line from the jar (slice 9).

Source: the 1.4.1 jar's blockstates/recipes/loot/lang for the 5
grime blocks left in the coverage table's remaining-23 row after
slice 8 (149 jar blockstate files minus 126 declared): `sculk_grime`,
`sculk_grime_bricks` (plural base) and the singular-brick variants
`sculk_grime_brick_slab`, `sculk_grime_brick_stairs`,
`sculk_grime_brick_wall` (spellings measured from the jar files;
the assertion id `sculk_grime_brick_stairs` is jar-exact).

Validated against the pin BEFORE anything is written (slices 6-8
discipline): every template must be a vanilla block in the prepared
26.3 facts with an item, only closed-schema fields are emitted
(`template`, `item`, `properties`), and no `sounds` field at all
(slice-3 crash lesson).

Behaviour verdict (jar code measured first): no dedicated grime
block class exists in the jar (0 classes named *Grime*); DDBlocks
registers vanilla `Block` (grime, bricks), `SlabBlock`, `StairBlock`
and `WallBlock` for the five ids. No random-tick/spreading/sculk
interaction behaviour is attached to the blocks themselves. The
base block's worldgen roles (Otherside `default_fluid` filler,
ore-feature targets replacing it, vegetation-patch ground state,
the `sculk_replaceables`/`gloomy_sculk_replaceable`/
`otherside_carver_replaceables` tags) ride the standing
`blocked(dimension-otherside-code-job)` row; no behaviour leg is
added by this slice.

Recipe verdicts (measured before carrying, per recipe):
- `minecraft:crafting_shaped` (5): carried, patterns verbatim
  (2x2 grime_ball -> sculk_grime; 2x2 grime_brick -> bricks;
  slab/stairs/wall from bricks).
- `minecraft:stonecutting` (3): carried. Plain-string ingredient,
  the prepared 26.3 vanilla shape the pin's crafting loader
  registers (`andesite_slab_from_andesite_stonecutting` anchor).
- `minecraft:smelting` `grime_brick` (1): carried (200t,
  grime_ball -> grime_brick; both items declared since slice 3;
  completes the grime_ball -> grime_brick -> bricks chain, the
  slice-6 completing-base precedent).
- Compatibility recipes outputting these blocks: 0 in the jar
  (measured by walking every `recipe/compatibility/**` file), so
  there is nothing to record-not-carried on that axis.

Loot:
- `sculk_grime`: jar alternatives table carried transformed to
  the 26.3 shape (slice-7 ore transform): silk-touch -> itself
  (singular `minecraft:tool/can_silk_touch`), else 2-4
  `grime_ball` (`set_count` uniform min 2 max 4 + explosion
  decay). `grime_ball` is declared since slice 3.
- bricks/stairs/wall: simplified self-drop (singular 26.3
  `condition`, slices 1-8 precedent).
- slab: simplified self-drop. Deviation: the jar's
  `block_state_property type=double -> set_count 2` condition is
  not modelled (half-state condition dropped, slice-6/8 slab
  precedent).

Tags (jar `mineable` values measured): pickaxe gains the bricks
base + 3 variants; shovel gains `sculk_grime` (the jar's only
shovel entry for this family). The pickaxe merge keeps the
sorted-union order slices 2/6/7/8 use; the shovel merge keeps
carry_echo's preserve-and-append order so its --check stays
green.

Run from the port root:  python3 tools/carry_grime.py [--check]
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
# `sculk_grime` rides the dirt template: it is the jar's shovel-
# mined, no-tool-required soft filler (mineable/shovel tag, loot
# drops grime balls instead of itself without silk touch), like
# vanilla dirt; its hardness/sounds ride the template (deviation
# recorded in notes, slices 2/6 template precedent). The bricks
# base + variants ride the deepslate-brick family (slice-8
# precedent; the jar pickaxe tag marks them stone-like).
BLOCKS = {
    "sculk_grime": ("minecraft:dirt", "grime"),
    "sculk_grime_bricks": ("minecraft:deepslate_bricks", "self"),
    "sculk_grime_brick_slab": (SLAB, "self"),
    "sculk_grime_brick_stairs": (STAIRS, "self"),
    "sculk_grime_brick_wall": (WALL, "self"),
}
PICKAXE_BLOCKS = [
    "sculk_grime_bricks", "sculk_grime_brick_slab",
    "sculk_grime_brick_stairs", "sculk_grime_brick_wall",
]
SHOVEL_BLOCKS = ["sculk_grime"]

SHAPED = [
    "sculk_grime", "sculk_grime_bricks", "sculk_grime_brick_slab",
    "sculk_grime_brick_stairs", "sculk_grime_brick_wall",
]

STONECUTTING = [
    "sculk_grime_brick_slab_from_sculk_grime_bricks_stonecutting",
    "sculk_grime_brick_stairs_from_sculk_grime_bricks_stonecutting",
    "sculk_grime_brick_wall_from_sculk_grime_bricks_stonecutting",
]

SMELTING = ["grime_brick"]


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
        if k == "conditions":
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


def transform_loot(data):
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

    for recipe in SHAPED + STONECUTTING + SMELTING:
        raw = json.loads(z.read(f"data/deeperdarker/recipe/{recipe}.json"))
        files[f"data/deeperdarker/recipe/{recipe}.json"] = dump(transform_recipe(raw))

    for block, (_template, kind) in BLOCKS.items():
        if kind == "grime":
            raw = json.loads(z.read(f"data/deeperdarker/loot_table/blocks/{block}.json"))
            files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(transform_loot(raw))
        else:
            files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(
                self_drop(f"deeperdarker:{block}"))

    # Pickaxe: sorted-union merge (slices 2/6/7/8 order).
    rel = "data/minecraft/tags/block/mineable/pickaxe.json"
    values = list(json.loads((ROOT / rel).read_text()).get("values", []))
    for block in PICKAXE_BLOCKS:
        v = f"deeperdarker:{block}"
        if v not in values:
            values.append(v)
    files[rel] = dump({"values": sorted(values)})

    # Shovel: carry_echo owns this file as preserve-and-append
    # (existing values keep their order, missing ones append), so
    # its --check stays green on the merged file.
    rel = "data/minecraft/tags/block/mineable/shovel.json"
    values = list(json.loads((ROOT / rel).read_text()).get("values", []))
    for block in SHOVEL_BLOCKS:
        v = f"deeperdarker:{block}"
        if v not in values:
            values.append(v)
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
        print(f"carry_grime --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} grime files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
