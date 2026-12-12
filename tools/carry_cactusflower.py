#!/usr/bin/env python3
"""Carry gloomy_cactus + lily_flower from the jar (slice 14).

Source: the 1.4.1 jar's blockstates/loot/lang/tags/recipes for the
two blocks named in the coverage table's remaining-6 row after
slice 13 (149 jar blockstate files minus 143 declared,
re-measured in `census-cactusflower-0.1.13.log`): `gloomy_cactus`
and `lily_flower` (spellings measured from the jar files).

Validated against the pin BEFORE anything is written (slices
6-13 discipline): every template must be a vanilla block in the
prepared 26.3 facts with an item and emission 0, only
closed-schema fields are emitted (`template`, `item`,
`state_properties`, `properties`), and no `sounds` field at
all (slice-3 crash lesson).

Behaviour verdicts (jar classes measured first by javap
signature listing only, no bytecode bodies read; pin surfaces
grepped before carrying):
- `DDBlocks` registers both blocks as `DeferredBlock<Block>`
  (javap Signature confirms the generic). Dedicated classes
  exist: `GloomyCactusBlock extends CactusBlock` (`canSurvive`,
  `getCollisionShape`/`getShape` over static `COLLISION_SHAPE` /
  `OUTLINE_SHAPE`; no random-tick override, so growth rides the
  inherited `CactusBlock` rule) and `LilyFlowerBlock extends
  FlowerBlock` (static `BooleanProperty WATERLOGGED`,
  `mayPlaceOn`, `createBlockStateDefinition`,
  `getStateForPlacement`, `getFluidState`; NO `useItemOn` on
  the block).
- `LilyFlowerItem extends ItemNameBlockItem` with a `useOn`
  override (signature only, body unread), registered in
  `DDItems` as `LILY_FLOWER` `DeferredItem<Item>` — the custom
  placement interaction for this pair lives on the ITEM, unlike
  slice 13's `IceLilyBlock.useItemOn` on the block. Re-check
  verdict: the pair cannot be jointly unblocked; each keeps its
  own blocked piece:
  `blocked(no-lily-flower-item-use-on)` (item-side, body
  unread, no pin expression claimed).
- Templates: `gloomy_cactus` rides `minecraft:cactus`
  (`CactusBlock` class in the pin's block-behaviours facts;
  the pin implements `Class::Cactus` growth —
  `level/tick.rs` `cactus_random_tick` — and
  `CactusBlock.entityInside` hurt, so the jar class's inherited
  growth/damage semantics ride the template; state set is
  exactly `{age}`, also measured from the jar worldgen
  `gloomy_sculk_vegetation` entry placing the block with
  `Properties age=0`). `lily_flower` rides `minecraft:poppy`
  (`FlowerBlock` + `VegetationBlock` + `SuspiciousEffectHolder`
  in the facts; no template properties) plus the pin's
  own-property channel `state_properties` (`content.rs`:
  "State properties of its own, which its template does not
  have"; boolean values false/true) declaring `waterlogged`
  — giving the jar-exact `{waterlogged}` state set (a facts
  grep shows poppy carries none and no FlowerBlock template
  carries `waterlogged`). The template shapes/hardness/sounds
  ride both declarations (deviation): the jar's custom shape
  values live in unread registration bytecode.
- Placement soils: `GloomyCactusBlock.canSurvive` and
  `LilyFlowerBlock.mayPlaceOn` override their templates'
  survival rules (signatures measured); the template soils ride
  instead and the custom soils stay
  `blocked(no-gloomy-cactus-placement-soil)` /
  `blocked(no-lily-flower-placement-soil)`.
- `LilyFlowerBlock`'s constructor takes a suspicious-stew
  effect `Holder<MobEffect>` + duration (signature only); the
  effect identity lives in unread registration code, so it
  stays `blocked(no-measured-lily-flower-effect)` and the
  poppy template's effect rides (deviation).
- Light: both blocks' jar levels live only in registration
  code — no jar data file carries them and bytecode bodies are
  not read — so both carry their templates' emission (0) with
  no `light` override guessed: `blocked(no-measured-light-level)`
  (slice-10/11/12/13 precedent, re-derived for this pair).

Recipe verdict (measured before carrying): the jar walk over
every `recipe/**` file in EVERY namespace (389 files: 388
`deeperdarker` + 1 `minecraft`) found exactly **1 recipe**
naming either id — `data/minecraft/recipe/orange_dye.json`
(smelting: 1 `deeperdarker:gloomy_cactus` -> 1
`minecraft:orange_dye`, cookingtime 200, experience 1.0),
the jar's vanilla-namespace override of the 1.21.1
`minecraft:orange_dye` smelting recipe. The packager refuses
vanilla-namespace recipe files (measured on this slice's
ladder: `cargo horizon-mod build` errors on
`data/minecraft/recipe/orange_dye.json` — a mod adds files in
its own namespaces and to vanilla *tags*, not recipes), so
the recipe is carried in the mod's own namespace as
`deeperdarker:orange_dye_from_gloomy_cactus`, transformed to
the 26.3 shape (plain-string ingredient; prepared
`coal_from_smelting_coal_ore` anchor). Deviation: the recipe
id differs from the jar's; in 26.3 the vanilla tulip route is
the separate shapeless `orange_dye_from_orange_tulip`, so
this smelting recipe is additive either way. `lily_flower`
has **0 recipes** in any subtree —
nothing to carry, nothing to craft (the 1+0 census is
re-derived by `verify_cactusflower.py`).

Loot (jar tables transformed to the 26.3 shape, slices 7-13
transform discipline): both blocks are jar
`survives_explosion` self-drops (prepared `tinted_glass`
object-condition anchor).

Tags (jar values measured):
- `minecraft:small_flowers` (block and item): the jar's whole
  value list `[deeperdarker:lily_flower]` each (the pin names
  the `small_flowers` tag id in `level/data.rs`).
- `createaddition:plants` (item): the jar's whole value list
  `[gloomy_cactus, gloomy_grass, sculk_vines, sculk_tendrils]`
  — every member is declared after this slice, but the tag is
  still **recorded-not-carried**: it lives in a third-party
  compat namespace, and the packager refuses such files
  (measured on this slice's first ladder:
  `cargo horizon-mod build` errors "a mod adds files in its
  own namespaces ... to vanilla and convention (c) tags, ..."
  on `data/createaddition/tags/item/plants.json`). Slice 13's
  verdict therefore stands, now on measured grounds.
- Recorded-not-carried: the jar's NeoForge compostables data
  map (`data/neoforge/data_maps/item/compostables.json`:
  gloomy_cactus 0.5, lily_flower 0.65) is not carried — no
  port precedent ships item data-map entries (slice 13's
  ice_lily 0.65 entry likewise). The gloomy_cactus worldgen
  role in `gloomy_sculk_vegetation` rides the standing
  `blocked(dimension-otherside-code-job)` row (slice-9
  precedent).

Run from the port root:  python3 tools/carry_cactusflower.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> (template, item, own state properties). gloomy_cactus
# rides cactus (CactusBlock with exactly {age}, jar ""-variant
# blockstate over the age states). lily_flower rides poppy
# (FlowerBlock, no template properties) plus its own waterlogged
# boolean via the pin's state_properties channel.
BLOCKS = {
    "gloomy_cactus": ("minecraft:cactus", True, {}),
    "lily_flower": ("minecraft:poppy", True,
                    {"waterlogged": {"type": "boolean"}}),
}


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
    # gloomy_cactus's template state set must be exactly {age}
    # (the inherited CactusBlock AGE property the jar worldgen
    # places with age=0), and lily_flower's own property must
    # not collide with the poppy template's (empty) state set.
    cactus_props = facts["states"][defaults["minecraft:cactus"]][4].get("properties", {})
    if set(cactus_props) != {"age"}:
        raise SystemExit(f"cactus template properties {sorted(cactus_props)} != [age] (verdict stale)")
    poppy_props = facts["states"][defaults["minecraft:poppy"]][4].get("properties", {})
    if "waterlogged" in poppy_props:
        raise SystemExit("poppy template gained waterlogged (verdict stale)")
    # Loader verdict evidence: prepared 26.3 vanilla files must
    # ship the exact shapes this carry emits (survives_explosion
    # object condition; smelting plain-string ingredient).
    tinted_loot = (RES / "data/minecraft/loot_table/blocks/tinted_glass.json").read_text()
    if '"type": "minecraft:survives_explosion"' not in tinted_loot:
        raise SystemExit("prepared 26.3 loot anchor tinted_glass lacks survives_explosion object")
    smelt_anchor = (RES / "data/minecraft/recipe/coal_from_smelting_coal_ore.json").read_text()
    if '"type": "minecraft:smelting"' not in smelt_anchor or '"ingredient": "minecraft:coal_ore"' not in smelt_anchor:
        raise SystemExit("prepared 26.3 smelting anchor lacks plain-string ingredient shape")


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

    for block, (template, item, own) in BLOCKS.items():
        decl = {"template": template, "properties": {}, "item": item}
        if own:
            decl["state_properties"] = own
        files[f"data/deeperdarker/horizon/block/{block}.json"] = dump(decl)

    for block in BLOCKS:
        raw = json.loads(z.read(f"data/deeperdarker/loot_table/blocks/{block}.json"))
        files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(transform_loot(raw))

    # The jar's one recipe for this pair (see the verdict
    # above): smelting gloomy_cactus -> orange_dye, carried in
    # the mod's own namespace because the packager refuses
    # vanilla-namespace recipe files (measured).
    jar_recipe = json.loads(z.read("data/minecraft/recipe/orange_dye.json"))
    if jar_recipe.get("type") != "minecraft:smelting":
        raise SystemExit(f"jar orange_dye recipe type {jar_recipe.get('type')} != smelting (verdict stale)")
    ingredient = jar_recipe.get("ingredient", {})
    result = jar_recipe.get("result", {})
    if ingredient.get("item") != "deeperdarker:gloomy_cactus" or result.get("id") != "minecraft:orange_dye":
        raise SystemExit(f"jar orange_dye recipe changed: {jar_recipe!r} (verdict stale)")
    files["data/deeperdarker/recipe/orange_dye_from_gloomy_cactus.json"] = dump({
        "type": "minecraft:smelting",
        "category": jar_recipe.get("category", "misc"),
        "cookingtime": num(jar_recipe.get("cookingtime", 200)),
        "experience": num(jar_recipe.get("experience", 0)),
        "ingredient": "deeperdarker:gloomy_cactus",
        "result": {"id": "minecraft:orange_dye"},
    })

    # small_flowers (block + item): the jar's whole value lists.
    for side in ("block", "item"):
        rel = f"data/minecraft/tags/{side}/small_flowers.json"
        jar_vals = json.loads(z.read(rel))["values"]
        files[rel] = dump({"values": jar_vals})

    # createaddition:plants (item) is recorded-not-carried (see
    # the docstring): the packager refuses third-party
    # namespaces, measured on this slice's first ladder run.

    lang_path = ROOT / "assets/deeperdarker/lang/en_us.json"
    lang = json.loads(lang_path.read_text())
    for key in ("block.deeperdarker.gloomy_cactus",
                "block.deeperdarker.lily_flower",
                "item.deeperdarker.lily_flower"):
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
        print(f"carry_cactusflower --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} cactusflower files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
