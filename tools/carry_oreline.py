#!/usr/bin/env python3
"""Carry the gloomslate ore line from the jar (slice 7).

Source: the 1.4.1 jar's blockstates/recipes/loot/lang for the 11
remaining gloomslate-family blocks measured in slice 6 (41 gloomslate
blockstates in total, 30 already declared in slices 1+6):
8 `gloomslate_*_ore` blocks (coal, copper, gold, iron, lapis,
redstone, diamond, emerald), `enriched_gloomslate_bricks`,
`gloomslate_light`, `gloomslate_pot`.

Validated against the pin BEFORE anything is written (slice-6
discipline): every template must be a vanilla block in the prepared
26.3 facts with an item, only closed-schema fields are emitted
(`template`, `item`, `properties`), and no `sounds` field at all
(slice-3 crash lesson: the pin wants a block id there; templates
supply their own sounds).

Recipe verdicts (measured before carrying, per recipe):
- `minecraft:smelting` (8): carried. Plain-string ingredient, the
  vanilla 26.3 shape the pin's crafting loader registers
  (`crates/horizon-client/src/crafting.rs` `"minecraft:smelting"`,
  prepared `iron_ingot_from_smelting_deepslate_iron_ore.json`).
- `minecraft:blasting` (8): carried, same evidence
  (`"minecraft:blasting"` loader + prepared blasting vanilla file).
- `minecraft:crafting_shaped` `gloomslate_light` (1): carried
  (4 gloomslate + 1 sculk_gleam, pattern ` G /GSG/ G `).
- `deeperdarker:gloomslate_pot_recipe` `gloomslate_pot` (1):
  recorded-not-carried. The jar file is
  `{"type":"deeperdarker:gloomslate_pot_recipe","category":"misc"}`
  with no ingredient/result to transform, and the pin registers no
  such type (`grep gloomslate_pot_recipe` over the pin crates and
  SDK api-source: 0 hits); per `docs/modpacks.md` a recipe whose
  type no installed mod registers is logged and skipped, so
  emitting it would ship dead data. The block itself is carried
  as a plain `decorated_pot`-template block (slice-2 vase
  precedent).

Loot:
- 8 ores: jar tables carried transformed to the 26.3 shape (the
  prepared vanilla ore tables, e.g. `deepslate_iron_ore.json`):
  silk-touch `match_tool` condition -> singular
  `minecraft:tool/can_silk_touch`, `functions` -> `modifier`,
  `"add": false` dropped, integral floats -> ints. The raw second
  alternative (with set_count/apply_bonus ore_drops or
  uniform_bonus_count) is preserved.
- `enriched_gloomslate_bricks`: simplified self-drop. Deviation:
  the jar drops `cobbled_gloomslate` plus a 20%-weight `lite`
  item (weight-4 empty / weight-1 lite pool); `lite` is not
  declared in this port (it is the `lite_block` family's item,
  out of this slice), so the jar table cannot be carried
  faithfully; self-drop follows the slice-2 ore/vase precedent.
- `gloomslate_light`: jar table is already a self-drop
  (`survives_explosion` pool condition); carried in the singular
  26.3 entry-condition shape.
- `gloomslate_pot`: simplified self-drop. Deviation: the jar
  alternatives drop `minecraft:sherds` dynamically when
  `cracked=true`, else the pot copying `pot_decorations` from its
  block entity; this port declares the pot on the plain template
  without a pot block entity (`blocked(no-gloomslate-pot-block-entity)`,
  the slice-2 `ancient_vase` precedent).

Run from the port root:  python3 tools/carry_oreline.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> (template, loot kind). All item=true. Validated below.
BLOCKS = {
    "gloomslate_coal_ore": ("minecraft:deepslate_coal_ore", "ore"),
    "gloomslate_copper_ore": ("minecraft:deepslate_copper_ore", "ore"),
    "gloomslate_gold_ore": ("minecraft:deepslate_gold_ore", "ore"),
    "gloomslate_iron_ore": ("minecraft:deepslate_iron_ore", "ore"),
    "gloomslate_lapis_ore": ("minecraft:deepslate_lapis_ore", "ore"),
    "gloomslate_redstone_ore": ("minecraft:deepslate_redstone_ore", "ore"),
    "gloomslate_diamond_ore": ("minecraft:deepslate_diamond_ore", "ore"),
    "gloomslate_emerald_ore": ("minecraft:deepslate_emerald_ore", "ore"),
    "enriched_gloomslate_bricks": ("minecraft:deepslate_bricks", "self"),
    "gloomslate_light": ("minecraft:glowstone", "self"),
    "gloomslate_pot": ("minecraft:decorated_pot", "self"),
}

SMELTING = [
    "coal_from_smelting_gloomslate_coal_ore",
    "copper_ingot_from_smelting_gloomslate_copper_ore",
    "diamond_from_smelting_gloomslate_diamond_ore",
    "emerald_from_smelting_gloomslate_emerald_ore",
    "gold_ingot_from_smelting_gloomslate_gold_ore",
    "iron_ingot_from_smelting_gloomslate_iron_ore",
    "lapis_lazuli_from_smelting_gloomslate_lapis_ore",
    "redstone_from_smelting_gloomslate_redstone_ore",
]
BLASTING = [
    "coal_from_blasting_gloomslate_coal_ore",
    "copper_ingot_from_blasting_gloomslate_copper_ore",
    "diamond_from_blasting_gloomslate_diamond_ore",
    "emerald_from_blasting_gloomslate_emerald_ore",
    "gold_ingot_from_blasting_gloomslate_gold_ore",
    "iron_ingot_from_blasting_gloomslate_iron_ore",
    "lapis_lazuli_from_blasting_gloomslate_lapis_ore",
    "redstone_from_blasting_gloomslate_redstone_ore",
]
SHAPED = ["gloomslate_light"]
# Recorded-not-carried: pin loader verdict above.
BLOCKED_RECIPES = ["gloomslate_pot"]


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
    # Smelting/blasting verdict evidence: prepared 26.3 vanilla files
    # must ship the plain-string form this carry emits.
    for fname, typ in (
        ("iron_ingot_from_smelting_deepslate_iron_ore", "minecraft:smelting"),
        ("iron_ingot_from_blasting_deepslate_iron_ore", "minecraft:blasting"),
    ):
        vanilla = json.loads((RES / f"data/minecraft/recipe/{fname}.json").read_text())
        if vanilla.get("type") != typ or not isinstance(vanilla.get("ingredient"), str):
            raise SystemExit(f"prepared 26.3 {typ} shape differs from the assumed plain-string form")
    # Pot verdict evidence: the jar file carries no ingredient/result.
    z = zipfile.ZipFile(JAR)
    pot = json.loads(z.read("data/deeperdarker/recipe/gloomslate_pot.json"))
    if pot.get("type") != "deeperdarker:gloomslate_pot_recipe" or "ingredient" in pot or "result" in pot:
        raise SystemExit(f"jar pot recipe shape differs from the recorded verdict: {pot}")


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
    if t in ("minecraft:smelting", "minecraft:blasting"):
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
        out[k] = clean(v)
    return out


def transform_condition(conds):
    # Jar ore tables: one match_tool(silk_touch) condition. The 26.3
    # shape (prepared vanilla ore tables) is the singular string.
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
    # Order like the prepared tables: type, condition/modifier, name.
    order = ["type", "condition", "modifier", "name", "weight", "children"]
    return {k: out[k] for k in order if k in out}


def transform_ore_loot(data):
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

    for recipe in SHAPED + SMELTING + BLASTING:
        raw = json.loads(z.read(f"data/deeperdarker/recipe/{recipe}.json"))
        files[f"data/deeperdarker/recipe/{recipe}.json"] = dump(transform_recipe(raw))

    for block, (_template, kind) in BLOCKS.items():
        if kind == "ore":
            raw = json.loads(z.read(f"data/deeperdarker/loot_table/blocks/{block}.json"))
            files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(transform_ore_loot(raw))
        else:
            files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(
                self_drop(f"deeperdarker:{block}"))

    # Merge into the pickaxe tag keeping the sorted-union order
    # slices 2/4/5/6 use, so their --checks stay green.
    rel = "data/minecraft/tags/block/mineable/pickaxe.json"
    values = list(json.loads((ROOT / rel).read_text()).get("values", []))
    for block in BLOCKS:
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
        print(f"carry_oreline --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} oreline files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
