#!/usr/bin/env python3
"""Carry gloomy_grass + ice_lily from the jar (slice 13).

Source: the 1.4.1 jar's blockstates/loot/lang/tags for the two
blocks named in the coverage table's remaining-8 row after
slice 12 (149 jar blockstate files minus 141 declared,
re-measured in `census-grasslily-0.1.12.log`): `gloomy_grass`
and `ice_lily` (spellings measured from the jar files).

Validated against the pin BEFORE anything is written (slices
6-12 discipline): every template must be a vanilla block in the
prepared 26.3 facts with an item and emission 0, only
closed-schema fields are emitted (`template`, `item`,
`state_properties`, `properties`), and no `sounds` field at
all (slice-3 crash lesson).

Behaviour verdicts (jar classes measured first by javap
signature listing only, no bytecode bodies read; pin surfaces
grepped before carrying):
- `DDBlocks` registers both blocks as `DeferredBlock<Block>`
  (javap Signature confirms the generic). Dedicated classes
  exist: `GloomyGrassBlock extends BushBlock` (`canSurvive`,
  `mayPlaceOn`, `getShape` with a static `SHAPE`; no state
  property fields, matching the jar's `""`-variant blockstate)
  and `IceLilyBlock extends BushBlock` (static
  `BooleanProperty HAS_FLOWER`, `useItemOn`, `entityInside`,
  `getStateForPlacement`, `mayPlaceOn`, `canSurvive`, state-
  dependent `getShape`/`getCollisionShape` over `LILY_PAD` /
  `FLOWER` shapes).
- Templates: `gloomy_grass` rides `minecraft:short_grass`
  (TallGrassBlock/Bush cross grass with NO state properties,
  exactly the jar's `""` form; its shears-only loot shape is
  the jar table's). `ice_lily` rides `minecraft:lily_pad`
  (LilyPadBlock/Bush, no template properties) plus the pin's
  own-property channel `state_properties` (`content.rs`:
  "State properties of its own, which its template does not
  have"; boolean values false/true) declaring
  `has_flower` — giving the jar-exact `has_flower=false/true`
  forms (149-template facts grep: no vanilla block carries a
  `has_flower` property). The template shapes/hardness/sounds
  ride both declarations (deviation): the jar's custom shape
  values live in registration bytecode, which is not read.
- Placement soils: both jar classes override `mayPlaceOn`
  (signatures measured); the template soils ride instead and
  the custom soils stay `blocked(no-gloomy-grass-placement-soil)`
  / `blocked(no-ice-lily-placement-soil)`.
- `IceLilyBlock.useItemOn` / `entityInside`: signature presence
  only, bodies unread, no pin expression claimed for the
  custom interactions: `blocked(no-ice-lily-use-item-on)` /
  `blocked(no-ice-lily-entity-inside)`. The placement form
  rides the template default over the own property's
  false-first value order (jar `getStateForPlacement` body
  unread; deviation recorded).
- Light: both blocks' jar levels live only in registration
  code — no jar data file carries them and bytecode bodies are
  not read — so both carry their templates' emission (0) with
  no `light` override guessed: `blocked(no-measured-light-level)`
  (slice-10/11/12 precedent, re-derived for this pair).
- `ice_lily`'s identity tags ride jar data the pin reads:
  `minecraft:inside_step_sound_blocks` (`motion.rs`
  `by_state("minecraft:inside_step_sound_blocks")`).

Recipe verdict (measured before carrying): the jar walk over
every `recipe/**` file (compatibility subtrees included)
found **0 recipes** naming either id, by output or by body,
so there is nothing to carry and nothing to craft — the pair
is worldgen/loot-obtained in the jar, not crafted (the
0-recipe census is re-derived by `verify_grasslily.py`).

Loot (jar tables transformed to the 26.3 shape, slices 7-12
transform discipline):
- `gloomy_grass`: jar pool conditioned on shears
  (`match_tool` items `minecraft:shears` -> singular
  `minecraft:tool/can_shear`, the prepared `seagrass` anchor)
  dropping itself, no else pool.
- `ice_lily`: jar `survives_explosion` self-drop (prepared
  `tinted_glass` object-condition anchor).

Tags (jar values measured; slice 10 recorded
`inside_step_sound_blocks` / `sword_efficient` not-carried
because their jar value lists named these two undeclared
blocks — both families complete with this slice):
- mineable/axe gains `gloomy_grass` + `ice_lily` (jar values;
  preserve-and-append merge onto the shared file,
  `carry_echo.py`/`carry_glowingveg.py` discipline, so their
  `--check`s stay green).
- `minecraft:inside_step_sound_blocks` (block): the jar's
  whole value list `[glowing_flowers, ice_lily]` (both now
  declared).
- `minecraft:sword_efficient` (block): the jar's whole value
  list `[glowing_grass, glowing_flowers, gloomy_grass,
  ice_lily]` (all now declared).
- Recorded-not-carried: `createaddition:plants` (item) names
  `gloomy_grass` but lives in another mod's compat namespace
  and also names the still-undeclared `gloomy_cactus`, so the
  compat tag is not carried (slice-6/7 compat precedent).

Run from the port root:  python3 tools/carry_grasslily.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> (template, item, own state properties). gloomy_grass
# rides short_grass (no-property Bush cross grass, jar "" form).
# ice_lily rides lily_pad (flat pad Bush base) plus its own
# has_flower boolean via the pin's state_properties channel.
BLOCKS = {
    "gloomy_grass": ("minecraft:short_grass", True, {}),
    "ice_lily": ("minecraft:lily_pad", True,
                 {"has_flower": {"type": "boolean"}}),
}
AXE_BLOCKS = ["gloomy_grass", "ice_lily"]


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
    # ice_lily's own property must not collide with the template's
    # state set, and no vanilla template may already carry it (the
    # facts grep behind the template choice).
    template_props = facts["states"][defaults["minecraft:lily_pad"]][4].get(
        "properties", {})
    if "has_flower" in template_props:
        raise SystemExit("lily_pad template gained has_flower (verdict stale)")
    # Loader verdict evidence: prepared 26.3 vanilla loot files must
    # ship the exact shapes this carry emits (can_shear string
    # condition, survives_explosion object).
    seagrass_loot = (RES / "data/minecraft/loot_table/blocks/seagrass.json").read_text()
    if '"condition": "minecraft:tool/can_shear"' not in seagrass_loot:
        raise SystemExit("prepared 26.3 loot anchor seagrass lacks can_shear string condition")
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
    items = c.get("predicate", {}).get("items")
    if items == "minecraft:shears":
        return "minecraft:tool/can_shear"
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

    # Mineable axe: preserve-and-append merge onto the shared file
    # (carry_echo/carry_glowingveg own it with the same discipline).
    files["data/minecraft/tags/block/mineable/axe.json"] = dump(
        merged_values("data/minecraft/tags/block/mineable/axe.json", AXE_BLOCKS))

    # inside_step_sound_blocks + sword_efficient: the jar value
    # lists whole (every member is declared after this slice).
    files["data/minecraft/tags/block/inside_step_sound_blocks.json"] = dump(
        {"values": ["deeperdarker:glowing_flowers", "deeperdarker:ice_lily"]})
    files["data/minecraft/tags/block/sword_efficient.json"] = dump(
        {"values": ["deeperdarker:glowing_grass", "deeperdarker:glowing_flowers",
                    "deeperdarker:gloomy_grass", "deeperdarker:ice_lily"]})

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
        print(f"carry_grasslily --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} grasslily files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
