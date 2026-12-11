#!/usr/bin/env python3
"""Carry the lite-block pair from the jar (slice 11).

Source: the 1.4.1 jar's blockstates/loot/recipes/lang for the two
lite blocks left in the coverage table's remaining-12 row after
slice 10 (149 jar blockstate files minus 137 declared):
`lite_block` and `bordered_lite_block` (spellings measured from the
jar files), plus the standalone `lite` item slice 7 recorded
undeclared.

Validated against the pin BEFORE anything is written (slices 6-10
discipline): every template must be a vanilla block in the prepared
26.3 facts with an item, only closed-schema fields are emitted
(`template`, `item`, `properties`), and no `sounds` field at all
(slice-3 crash lesson).

Behaviour verdicts (jar classes measured first by javap signature
listing only, no bytecode bodies read; pin surfaces grepped before
carrying):
- No dedicated lite class exists in the jar (0 classes named
  `*Lite*`): `DDBlocks` registers both blocks as
  `DeferredBlock<Block>` (plain vanilla Block) and `DDItems`
  registers `lite` as `DeferredItem<Item>` (plain vanilla Item).
  Both blockstates are `""`-variant `cube_all` models, so there is
  no state, tick, use or interaction behaviour to carry.
- Light: the declaration schema supports a `"light"` property
  override (pin `docs/modpacks.md` block-declaration example), but
  the jar's light levels for these blocks live only in its
  registration code — no jar data file carries them, and this
  campaign does not read bytecode bodies. The blocks therefore
  carry their templates' emission (0) and the levels are recorded
  `blocked(no-measured-light-level)`; no value is guessed
  (slice-10 precedent).

Recipe verdicts (measured before carrying, per recipe; every
`recipe/**` file walked, compatibility subtrees included — exactly
3 recipes name a lite id, all top-level):
- `minecraft:crafting_shaped` `bordered_lite_block` (1): carried
  (4 `gloomslate` in a cross around 1 `lite_block`, pattern
  ` G /GLG/ G `, plain-string 26.3 shape).
- `minecraft:crafting_shaped` `lite_block` (1): carried
  (2x2 `lite` -> 1 block).
- `minecraft:crafting_shapeless` `lite` (1): carried
  (1 `lite_block` -> 4 `lite`).
The jar's three recipe-unlock advancements for these recipes are
not carried, like every earlier slice's.

Loot (jar tables transformed to the 26.3 shape, slices 7-10
transform discipline):
- `lite_block`/`bordered_lite_block`: jar self-drop tables
  (`survives_explosion` pool condition, `bonus_rolls`/`random_sequence`
  dropped by the transform).
- `enriched_gloomslate_bricks` (slice 7's simplified self-drop,
  recorded there because `lite` was undeclared): now that `lite`
  is declared by this slice, the jar table is carried transformed
  (pool 1 `cobbled_gloomslate`; pool 2 weight-4 `empty` / weight-1
  `lite`). `carry_oreline.py` emits the identical bytes for this
  file, so both `--check`s stay green.

Tags (jar values measured): the mineable/pickaxe tag gains
`bordered_lite_block` only — `lite_block` is absent from the jar's
pickaxe tag (jar-exact omission, preserved). The merge keeps the
sorted-union order `carry_oreline.py` uses.

Run from the port root:  python3 tools/carry_liteblocks.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> (template, item). Both plain cube_all blocks on the
# deepslate template (the gloomslate-family base template slices
# 2/6 use for their cube bases); emission 0, light level blocked.
BLOCKS = {
    "lite_block": ("minecraft:deepslate", True),
    "bordered_lite_block": ("minecraft:deepslate", True),
}
NEW_ITEMS = ["lite"]
RECIPES = ["bordered_lite_block", "lite", "lite_block"]
PICKAXE_BLOCKS = ["bordered_lite_block"]


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def validate_against_pin(facts):
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]
    for block, (template, item) in BLOCKS.items():
        if template not in defaults:
            raise SystemExit(f"template {template} for {block} is not a vanilla block at the pin")
        if item:
            row_item = rows[defaults[template]].get("item")
            if row_item in (None, "minecraft:air"):
                raise SystemExit(f"template {template} for {block} has no item but item=true")
        if rows[defaults[template]]["emission"] != 0:
            raise SystemExit(f"template {template} for {block} emits light (verdict stale)")
    # Loader verdict evidence: prepared 26.3 vanilla files must ship
    # the exact shapes this carry emits (plain-string shaped and
    # shapeless ingredients/results, survives_explosion loot pool).
    vanilla = json.loads((RES / "data/minecraft/recipe/acacia_button.json").read_text())
    if vanilla.get("type") != "minecraft:crafting_shapeless" or \
            not all(isinstance(i, str) for i in vanilla.get("ingredients", [])):
        raise SystemExit("prepared 26.3 shapeless shape differs from the assumed plain-string form")
    deepslate_loot = (RES / "data/minecraft/loot_table/blocks/deepslate.json").read_text()
    if '"type": "minecraft:survives_explosion"' not in deepslate_loot:
        raise SystemExit("prepared 26.3 loot anchor deepslate lacks survives_explosion")


def ingredient(v):
    if isinstance(v, str):
        return v
    if "item" in v:
        return v["item"]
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


def transform_condition(conds):
    if len(conds) != 1:
        raise SystemExit(f"multi-condition loot not handled {conds!r}")
    c = conds[0]
    if c.get("condition") == "minecraft:survives_explosion":
        return {"type": "minecraft:survives_explosion"}
    raise SystemExit(f"unrecognised loot condition {c!r}")


def transform_entry(e):
    out = {}
    for k, v in e.items():
        if k == "type":
            out["type"] = v
        elif k == "children":
            out[k] = [transform_entry(c) for c in v]
        elif k == "functions":
            mods = [{"type": f["function"], **clean({kk: vv for kk, vv in f.items()
                                                       if kk not in ("function", "add", "conditions")})}
                    for f in v]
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
        pool = {}
        if p.get("conditions"):
            pool["condition"] = transform_condition(p["conditions"])
        pool["entries"] = [transform_entry(e) for e in p["entries"]]
        pool["rolls"] = clean(p["rolls"])
        pools.append(pool)
    return {"type": data.get("type", "minecraft:block"), "pools": pools}


def expected_files():
    files = {}
    z = zipfile.ZipFile(JAR)
    lang_jar = json.loads(z.read("assets/deeperdarker/lang/en_us.json"))

    for block, (template, item) in BLOCKS.items():
        decl = {"template": template, "properties": {}, "item": item}
        files[f"data/deeperdarker/horizon/block/{block}.json"] = dump(decl)

    for item in NEW_ITEMS:
        files[f"data/deeperdarker/horizon/item/{item}.json"] = dump(
            {"template": "minecraft:stick"})

    for recipe in RECIPES:
        raw = json.loads(z.read(f"data/deeperdarker/recipe/{recipe}.json"))
        files[f"data/deeperdarker/recipe/{recipe}.json"] = dump(transform_recipe(raw))

    for block in list(BLOCKS) + ["enriched_gloomslate_bricks"]:
        raw = json.loads(z.read(f"data/deeperdarker/loot_table/blocks/{block}.json"))
        files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(transform_loot(raw))

    # Pickaxe tag: sorted-union merge (carry_oreline's order), adding
    # the jar's one lite value; lite_block stays absent (jar-exact).
    rel = "data/minecraft/tags/block/mineable/pickaxe.json"
    values = list(json.loads((ROOT / rel).read_text()).get("values", []))
    for block in PICKAXE_BLOCKS:
        v = f"deeperdarker:{block}"
        if v not in values:
            values.append(v)
    files[rel] = dump({"values": sorted(values)})

    lang_path = ROOT / "assets/deeperdarker/lang/en_us.json"
    lang = json.loads(lang_path.read_text())
    for block in BLOCKS:
        key = f"block.deeperdarker.{block}"
        if key in lang_jar:
            lang[key] = lang_jar[key]
    for item in NEW_ITEMS:
        key = f"item.deeperdarker.{item}"
        if key in lang_jar:
            lang[key] = lang_jar[key]
    lang = {k: lang[k] for k in sorted(lang)}
    files["assets/deeperdarker/lang/en_us.json"] = dump(lang)
    return files


def main():
    check = "--check" in sys.argv
    facts = json.loads((RES / "facts.json").read_text())
    validate_against_pin(facts)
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
        print(f"carry_liteblocks --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} liteblocks files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
