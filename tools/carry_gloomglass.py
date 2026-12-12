#!/usr/bin/env python3
"""Carry gloomy_sculk + soundproof_glass from the jar (slice 12).

Source: the 1.4.1 jar's blockstates/loot/recipes/lang/tags for the
two blocks named in the coverage table's remaining-10 row after
slice 11 (149 jar blockstate files minus 139 declared, re-measured
in `census-gloomglass-0.1.11.log`): `gloomy_sculk` and
`soundproof_glass` (spellings measured from the jar files).

Validated against the pin BEFORE anything is written (slices 6-11
discipline): every template must be a vanilla block in the prepared
26.3 facts with an item and emission 0, only closed-schema fields
are emitted (`template`, `item`, `properties`), and no `sounds`
field at all (slice-3 crash lesson).

Behaviour verdicts (jar classes measured first by javap signature
listing only, no bytecode bodies read; pin surfaces grepped before
carrying):
- `DDBlocks` registers both blocks as `DeferredBlock<Block>`
  (javap Signature confirms the generic). No class named
  `*Soundproof*` exists in the jar. A dedicated
  `GloomySculkBlock` class does exist (`extends SculkBlock`,
  implements `BonemealableBlock` + `SculkBehaviour`,
  `performBonemeal` present), but no `DDBlocks` registration
  signature names it (all such lambdas return plain `Block`), so
  whether the registration instantiates it cannot be settled from
  signatures alone. The block therefore rides the
  `minecraft:sculk` template (pin class `SculkBlock` +
  `SculkBehaviour` interface, the slice-5 `blooming_sculk_stone`
  precedent); the custom bonemeal spread is recorded
  `blocked(no-gloomy-sculk-bonemeal-spread)` and not claimed.
- Light: both blocks' jar levels live only in registration code —
  no jar data file carries them and bytecode bodies are not read —
  so both carry their templates' emission (0) with no `light`
  override guessed: `blocked(no-measured-light-level)`
  (slice-10/11 precedent).
- `soundproof_glass`'s jar model is `cube_all` with
  `render_type: minecraft:translucent` — the vanilla `glass`
  template's shape (TransparentBlock/HalfTransparentBlock,
  `force_translucent` texture in the prepared model). Its
  functional identity rides data tags the pin reads:
  `minecraft:impermeable` (`animate_tick.rs` `by_state`) and
  `minecraft:occludes_vibration_signals` (`sculk.rs`
  `sculk_prepare`, `warden.rs`). Both tag files are carried; the
  `c:glass_blocks` pair is carried as jar data (0 pin hits for
  that id — no in-pin claim).

Recipe verdicts (measured before carrying, per recipe; every
`recipe/**` file walked, compatibility subtrees included):
- `gloomy_sculk`: **no crafting recipe exists in the jar**. Its
  only recipe-subtree hit is
  `compatibility/pneumaticcraft/block_heat_properties/deeperdarker/
  gloomy_geyser.json` (`pneumaticcraft:heat_properties`, cold
  transform of the undeclared `gloomy_geyser`) —
  recorded-not-carried (`blocked(pneumaticcraft:heat_properties)`;
  0 hits for that type over the pin crates and SDK api-source, so
  emitting it would ship dead data, the slice-6/7 compat
  precedent). This corrects the slice-11 next-slice note's
  "one jar recipe each" census line: the artifact wins.
- `minecraft:crafting_shaped` `soundproof_glass` (1): carried
  (4 `deeperdarker:soul_dust` in a cross around 1
  `minecraft:glass` -> 2, pattern ` S /SGS/ S `, category
  `building`, plain-string 26.3 shape; prepared `lantern.json`
  anchor re-checked). The jar's recipe-unlock advancement is not
  carried, like every earlier slice's.

Loot (jar tables transformed to the 26.3 shape, slices 7-11
transform discipline):
- `gloomy_sculk`: the jar table is a single silk-touch-gated
  self-drop pool with **no else pool** (breaking it without silk
  touch drops nothing, exactly like prepared vanilla
  `sculk.json`, the shape anchor): `match_tool` silk-touch ->
  singular `minecraft:tool/can_silk_touch`.
- `soundproof_glass`: jar `survives_explosion` self-drop
  (prepared `tinted_glass.json` object-condition anchor).

Tags (jar values measured):
- mineable/hoe gains `gloomy_sculk` (jar value; preserve-and-append
  merge onto the shared file, `carry_echo.py`/`carry_glowingveg.py`
  discipline, so both `--check`s stay green).
- `minecraft:impermeable` and `minecraft:occludes_vibration_signals`
  (block): jar value lists are exactly `[deeperdarker:
  soundproof_glass]`.
- `c:glass_blocks` (block and item): jar value lists are exactly
  `[deeperdarker:soundproof_glass]`.
- The jar's deeperdarker worldgen tags naming `gloomy_sculk`
  (`gloomslate_replaceable`, `gloomy_sculk_replaceable`,
  `otherside_carver_replaceables`, `overcast_column_base`,
  `overcast_column_replaceable`) are worldgen inputs for the
  uncarried Otherside features; they ride the standing
  `blocked(dimension-otherside-code-job)` row and are not carried
  (slice-9 precedent).

Run from the port root:  python3 tools/carry_gloomglass.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> (template, item). gloomy_sculk rides the sculk
# template (SculkBlock class + silk-touch-only vanilla loot shape,
# slice-5 precedent); soundproof_glass rides glass (translucent
# cube_all jar model anchor). Both emission 0; light blocked.
BLOCKS = {
    "gloomy_sculk": ("minecraft:sculk", True),
    "soundproof_glass": ("minecraft:glass", True),
}
RECIPES = ["soundproof_glass"]
HOE_BLOCKS = ["gloomy_sculk"]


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
    # the exact shapes this carry emits (plain-string shaped recipe,
    # silk-touch loot condition string, survives_explosion object).
    lantern = json.loads((RES / "data/minecraft/recipe/lantern.json").read_text())
    if lantern.get("type") != "minecraft:crafting_shaped" or \
            not all(isinstance(v, str) for v in lantern.get("key", {}).values()):
        raise SystemExit("prepared 26.3 shaped shape differs from the assumed plain-string form")
    sculk_loot = (RES / "data/minecraft/loot_table/blocks/sculk.json").read_text()
    if '"condition": "minecraft:tool/can_silk_touch"' not in sculk_loot:
        raise SystemExit("prepared 26.3 loot anchor sculk lacks can_silk_touch string condition")
    tinted_loot = (RES / "data/minecraft/loot_table/blocks/tinted_glass.json").read_text()
    if '"type": "minecraft:survives_explosion"' not in tinted_loot:
        raise SystemExit("prepared 26.3 loot anchor tinted_glass lacks survives_explosion object")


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


def match_tool_term(c):
    ench = c.get("predicate", {}).get("predicates", {}).get("minecraft:enchantments", [])
    if any(e.get("enchantments") == "minecraft:silk_touch" for e in ench):
        return "minecraft:tool/can_silk_touch"
    raise SystemExit(f"unrecognised match_tool predicate {c!r}")


def transform_condition(conds):
    if len(conds) != 1:
        raise SystemExit(f"multi-condition loot not handled {conds!r}")
    c = conds[0]
    if c.get("condition") == "minecraft:survives_explosion":
        return {"type": "minecraft:survives_explosion"}
    if c.get("condition") == "minecraft:match_tool":
        return match_tool_term(c)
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


def merged_values(rel, additions):
    path = ROOT / rel
    values = list(json.loads(path.read_text()).get("values", [])) if path.exists() else []
    for block in additions:
        v = f"deeperdarker:{block}"
        if v not in values:
            values.append(v)
    return {"values": values}


def expected_files():
    files = {}
    z = zipfile.ZipFile(JAR)
    lang_jar = json.loads(z.read("assets/deeperdarker/lang/en_us.json"))

    for block, (template, item) in BLOCKS.items():
        decl = {"template": template, "properties": {}, "item": item}
        files[f"data/deeperdarker/horizon/block/{block}.json"] = dump(decl)

    for recipe in RECIPES:
        raw = json.loads(z.read(f"data/deeperdarker/recipe/{recipe}.json"))
        files[f"data/deeperdarker/recipe/{recipe}.json"] = dump(transform_recipe(raw))

    for block in BLOCKS:
        raw = json.loads(z.read(f"data/deeperdarker/loot_table/blocks/{block}.json"))
        files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(transform_loot(raw))

    # Mineable hoe: preserve-and-append merge onto the shared file
    # (carry_echo/carry_glowingveg own it with the same discipline).
    files["data/minecraft/tags/block/mineable/hoe.json"] = dump(
        merged_values("data/minecraft/tags/block/mineable/hoe.json", HOE_BLOCKS))

    # Soundproof tags: jar value lists are exactly [soundproof_glass].
    for rel in (
        "data/minecraft/tags/block/impermeable.json",
        "data/minecraft/tags/block/occludes_vibration_signals.json",
        "data/c/tags/block/glass_blocks.json",
        "data/c/tags/item/glass_blocks.json",
    ):
        files[rel] = dump({"values": ["deeperdarker:soundproof_glass"]})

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
        print(f"carry_gloomglass --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} gloomglass files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
