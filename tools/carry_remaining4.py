#!/usr/bin/env python3
"""Carry gloomy_geyser + infested_sculk + porous_sculk_gleam (slice 15).

Source: the 1.4.1 jar's blockstates/loot/lang/tags/recipes for the
three carried blocks of the coverage table's remaining-4 row after
slice 14 (149 jar blockstate files minus 145 declared, re-measured
in `census-remaining4-0.1.14.log`): `gloomy_geyser`,
`infested_sculk`, `porous_sculk_gleam`. The fourth row member,
`sculk_jaw`, is NOT declared this slice (see below).

Validated against the pin BEFORE anything is written (slices
6-14 discipline): every template must be a vanilla block in the
prepared 26.3 facts with an item and emission 0, only
closed-schema fields are emitted (`template`, `item`,
`state_properties`, `properties`), and no `sounds` field at
all (slice-3 crash lesson).

Behaviour verdicts (jar classes measured first by javap
signature listing only, no bytecode bodies read; pin surfaces
grepped before carrying):
- `DDBlocks` registers `gloomy_geyser` as
  `DeferredBlock<GeyserBlock>`, the other three row members as
  `DeferredBlock<Block>` (javap Signature confirms the generics).
  Dedicated classes: `GeyserBlock extends Block` (`animateTick`,
  `stepOn` only); `InfestedSculkBlock extends Block`
  (constructor takes a host `Block`, `stepOn`, `spawnAfterBreak`);
  `PorousSculkGleamBlock extends Block` (static
  `IntegerProperty GEL_LEVEL`, `randomTick`, `useItemOn`,
  `hasAnalogOutputSignal`/`getAnalogOutputSignal`);
  `SculkJawBlock extends BaseEntityBlock` (static
  `BITING`/`CAN_BITE`, `stepOn`, scheduled `tick`, `entityInside`,
  `onRemove`, `newBlockEntity`) with `SculkJawBlockEntity`
  (`stealXP`, `storedXP`, load/saveAdditional).
- Templates: all three carried blocks ride `minecraft:sculk`
  (pin facts: `SculkBlock` + `SculkBehaviour`, no properties,
  item present, emission 0 — the slice-12 `gloomy_sculk`
  precedent). The jar blockstates are `""` forms on sculk-family
  models (gloomy_geyser `cube_top` with the gloomy_sculk side
  texture; infested_sculk on the jar's own `block/sculk` model
  with `minecraft:block/sculk` item parent), so the
  property-free sculk template gives the jar-exact empty state
  set for the first two. `porous_sculk_gleam` adds its own
  `gel_level` through the pin's `state_properties` channel
  (`content.rs`: "State properties of its own, which its
  template does not have") as an enum of "0".."6" — the pin's
  `StateProperty::Enum` values fan the states out in declared
  order, first value default, giving the jar-exact
  `{gel_level}` state set the seven jar blockstate variants
  declare (no vanilla template carries a `gel_level`
  property). The template shapes/hardness/sounds and the sculk
  template's class behaviour ride all three declarations
  (deviation, slices 10-14 precedent).
- Blocked pieces (signature presence only, bodies unread, no
  pin expression claimed):
  `blocked(no-geyser-animate-tick)` /
  `blocked(no-geyser-step-on)` (GeyserBlock's particle/sound
  tick and step effect);
  `blocked(no-infested-sculk-step-on)` /
  `blocked(no-infested-sculk-spawn-after-break)`
  (InfestedSculkBlock — the spawned subject is not named here:
  its identity lives in the unread constructor/body);
  `blocked(no-porous-sculk-gleam-random-tick)` /
  `blocked(no-porous-sculk-gleam-use-item-on)` (the jar lang's
  `subtitles.block.porous_sculk_gleam.shear` key is the only
  interaction evidence; the subtitle key itself is not carried,
  like the compostables data map in slices 13-14) /
  `blocked(no-porous-sculk-gleam-analog-output)` (the
  gel_level-driven comparator signal; the sculk template's none
  rides).
- Light: all three blocks' jar levels live only in registration
  code — no jar data file carries them and bytecode bodies are
  not read — so all carry their template's emission (0) with no
  `light` override guessed: `blocked(no-measured-light-level)`
  (slices 10-14 precedent, re-derived for this row).
- `sculk_jaw` stays `blocked(no-sculk-jaw-block-entity)`:
  the census confirms a `BaseEntityBlock` whose behaviour core
  is its block entity (XP steal/store, save/load) plus
  biting/tick/entityInside pieces — no piece is expressible as
  a plain template carry, and no predecessor slice declared it
  as a placeholder (unlike the slice-2 vase / slice-7 pot,
  whose BE behaviour was always recorded as the blocked piece
  of an otherwise-carried inert block; the jaw's state and
  tick pieces are inseparable from its BE here). Not declared.

Recipe verdict (measured before carrying): the jar walk over
every `recipe/**` file in EVERY namespace (389 files: 388
deeperdarker + 1 minecraft) found exactly **1 recipe** naming
any of the three carried ids — `compatibility/pneumaticcraft/
block_heat_properties/deeperdarker/gloomy_geyser.json`
(`pneumaticcraft:heat_properties`, cold-transforms
gloomy_geyser to gloomy_sculk). Recorded-not-carried:
`blocked(pneumaticcraft:heat_properties)` (0 grep hits for
that type id over the pin crates and SDK api-source, and the
type belongs to PneumaticCraft, which this port does not
carry — the slice-6/7/12 compat precedent; emitting it would
ship dead data). `infested_sculk` and `porous_sculk_gleam`
have **0 recipes** in any subtree — nothing to carry, nothing
to craft (the census is re-derived by
`verify_remaining4.py`). `sculk_jaw` also has 0 (moot: the
block is undeclared).

Loot (jar tables transformed to the 26.3 shape, slices 7-14
transform discipline): `gloomy_geyser` is a single
silk-touch-gated self-drop pool with no else pool (prepared
vanilla `sculk` anchor shape — byte-identical pool to
`gloomy_sculk`'s slice-12 table). `infested_sculk` is the same
silk-gated single pool but its entry names
`minecraft:sculk`, not itself — transformed verbatim (the
entry name is jar data). `porous_sculk_gleam` is a
`survives_explosion` self-drop (prepared `tinted_glass`
object-condition anchor).

Tags (jar values measured):
- `minecraft:mineable/hoe` (block): preserve-and-append merge
  (carry_echo/carry_glowingveg/carry_gloomglass discipline, so
  every predecessor `--check` stays green) adding
  `gloomy_geyser`, `porous_sculk_gleam`, `infested_sculk` in
  their jar hoe-list relative order. `sculk_jaw` is NOT added
  (undeclared).
- Recorded-not-carried: the compat tags naming gloomy_geyser
  (`alexsmobs:froststalker_fears`, `create:passive_boiler_heaters`,
  `farmersdelight:heat_sources`) live in third-party
  namespaces the packager refuses (measured slice 14) — no port
  files ship for them. The deeperdarker worldgen tags naming
  gloomy_geyser (`gloomslate_replaceable`,
  `overcast_column_replaceable`) and infested_sculk
  (`deeplands_column_base`, `deeplands_column_replaceable`)
  ride the standing `blocked(dimension-otherside-code-job)`
  row (slices 9/12/13 precedent), not carried.

Run from the port root:  python3 tools/carry_remaining4.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> (template, item, own state properties). All three
# ride minecraft:sculk (property-free, emission 0, item=sculk);
# porous_sculk_gleam adds its own gel_level enum 0..6 via the
# pin's state_properties channel.
BLOCKS = {
    "gloomy_geyser": ("minecraft:sculk", True, {}),
    "infested_sculk": ("minecraft:sculk", True, {}),
    "porous_sculk_gleam": ("minecraft:sculk", True,
                           {"gel_level": {"type": "enum",
                                          "values": ["0", "1", "2", "3", "4", "5", "6"]}}),
}

# Jar hoe-list relative order of the three new members (the jar
# list: ... gloomy_sculk, gloomy_geyser, sculk_gleam,
# porous_sculk_gleam, glowing_*, ..., infested_sculk, sculk_jaw).
HOE_BLOCKS = ["gloomy_geyser", "porous_sculk_gleam", "infested_sculk"]


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def validate_against_pin(facts):
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]
    for block, (template, item, _own) in BLOCKS.items():
        if template not in defaults:
            raise SystemExit(f"template {template} for {block} is not a vanilla block at the pin")
        if item:
            row_item = rows[defaults[template]].get("item")
            if row_item in (None, "minecraft:air"):
                raise SystemExit(f"template {template} for {block} has no item but item=true")
        if rows[defaults[template]]["emission"] != 0:
            raise SystemExit(f"template {template} for {block} emits light (verdict stale)")
    # The sculk template must carry no properties of its own (the
    # jar-exact "" state sets of geyser/infested ride it bare,
    # and porous adds only its own gel_level on top).
    sculk_props = facts["states"][defaults["minecraft:sculk"]][4].get("properties", {})
    if sculk_props:
        raise SystemExit(f"sculk template properties {sorted(sculk_props)} != [] (verdict stale)")
    # Loader verdict evidence: prepared 26.3 vanilla files must
    # ship the exact shapes this carry emits (can_silk_touch
    # string condition; survives_explosion object condition).
    sculk_loot = (RES / "data/minecraft/loot_table/blocks/sculk.json").read_text()
    if '"condition": "minecraft:tool/can_silk_touch"' not in sculk_loot:
        raise SystemExit("prepared 26.3 loot anchor sculk lacks can_silk_touch string condition")
    tinted_loot = (RES / "data/minecraft/loot_table/blocks/tinted_glass.json").read_text()
    if '"type": "minecraft:survives_explosion"' not in tinted_loot:
        raise SystemExit("prepared 26.3 loot anchor tinted_glass lacks survives_explosion object")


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

    for block, (template, item, own) in BLOCKS.items():
        decl = {"template": template, "properties": {}, "item": item}
        if own:
            decl["state_properties"] = own
        files[f"data/deeperdarker/horizon/block/{block}.json"] = dump(decl)

    for block in BLOCKS:
        raw = json.loads(z.read(f"data/deeperdarker/loot_table/blocks/{block}.json"))
        files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(transform_loot(raw))

    # Mineable hoe: preserve-and-append merge onto the shared file
    # (carry_echo/carry_glowingveg/carry_gloomglass own it with
    # the same discipline, so their --checks stay green).
    files["data/minecraft/tags/block/mineable/hoe.json"] = dump(
        merged_values("data/minecraft/tags/block/mineable/hoe.json", HOE_BLOCKS))

    # Compat tags (alexsmobs/create/farmersdelight) and the
    # deeperdarker worldgen tags are recorded-not-carried (see
    # the docstring): no files ship for them.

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
        print(f"carry_remaining4 --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} remaining4 files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
