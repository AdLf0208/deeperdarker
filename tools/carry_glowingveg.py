#!/usr/bin/env python3
"""Carry the glowing vegetation set from the jar (slice 10).

Source: the 1.4.1 jar's blockstates/loot/lang for the 6 glowing
vegetation blocks left in the coverage table's remaining-18 row
after slice 9 (149 jar blockstate files minus 131 declared):
`glowing_flowers`, `glowing_grass`, `glowing_roots`,
`glowing_roots_plant`, `glowing_vines`, `glowing_vines_plant`
(spellings measured from the jar files).

Validated against the pin BEFORE anything is written (slices 6-9
discipline): every template must be a vanilla block in the prepared
26.3 facts with an item where item=true, only closed-schema fields
are emitted (`template`, `item`, `properties`), and no `sounds`
field at all (slice-3 crash lesson).

Behaviour verdicts (jar classes measured first by javap signature
listing only, no bytecode bodies read; pin surfaces grepped before
carrying):
- Dedicated classes exist: `GlowingFlowersBlock extends BushBlock`
  (FACING), `GlowingGrassBlock extends BushBlock` (WATERLOGGED),
  `GlowingRootsBlock`/`GlowingVinesBlock extend GrowingPlantHeadBlock`
  (bonemeal growth), `GlowingRootsPlantBlock extends
  GrowingPlantBodyBlock`, `GlowingVinesPlantBlock extends
  GrowingPlantBodyBlock` (BERRIES, `useWithoutItem` berry pick,
  bonemeal-to-berries). DDBlocks registers the flowers/grass as
  generic `DeferredBlock<Block>` and the roots/vines pairs as their
  dedicated classes.
- Growth/bonemeal/berry-pick: the pin implements these behaviour
  classes (`Class::GrowingPlantHead` random tick in
  `crates/horizon-world/src/level/tick.rs`, bonemeal kinds in
  `level/bonemeal.rs`, cave-vine berry pick in `level/interact.rs`),
  and content blocks take their template's behaviour class (the
  crop-on-wheat-template precedent), so the vine pairs ride the
  `minecraft:cave_vines`/`weeping_vines` templates like slice 2's
  sculk vines/tendrils. Proven in game by the slice-10 e2e legs.
- Climb: the pin resolves the `climbable` block tag for entity
  climbing (`crates/horizon-world/src/climbing.rs`), so the jar's
  climbable tag is carried as data (all 6 jar values declared now).
- Light: the declaration schema supports a `"light"` property
  override (pin `docs/modpacks.md` block-declaration example), but
  the jar's light levels for these blocks live only in its
  registration code — no jar data file carries them, and this
  campaign does not read bytecode bodies. The blocks therefore
  carry their templates' emission (0) and the levels are recorded
  `blocked(no-measured-light-level)`; no value is guessed.
- Worldgen: the jar's `deeperdarker:glowing_roots` and
  `deeperdarker:vine` configured-feature types are custom Java
  feature classes with no pin registration surface; their roles
  ride the standing `blocked(dimension-otherside-code-job)` row.

Recipe verdicts (measured before carrying, per recipe): the jar
walk over every `recipe/**` file (compatibility subtrees included)
found **0 recipes** naming any of the 6 ids, by output or by body,
so there is nothing to carry and nothing to craft — the family is
worldgen/bonemeal-obtained in the jar, not crafted.

Loot (all jar tables transformed to the 26.3 shape, slices 7-9
transform discipline; prepared-vanilla anchors re-checked in
`validate_against_pin`):
- `glowing_flowers`: jar self-drop table (survives_explosion).
- `glowing_grass`: jar pool conditioned on shears
  (`minecraft:tool/can_shear`, the prepared `seagrass` anchor).
- `glowing_roots`/`glowing_roots_plant`: jar alternatives table
  (shears-or-silk-touch -> the roots item, else fortune
  `table_bonus` chances 0.33/0.55/0.77/1.0) — byte-shape identical
  to the prepared 26.3 `weeping_vines` table the roots ride.
- `glowing_vines`: the jar ships **no loot table** for the head
  block, so none is carried (it drops nothing, like the jar).
- `glowing_vines_plant`: jar pool conditioned on
  `berries=true` (`match_block` shape, the prepared
  `cave_vines_plant` anchor) dropping `bloom_berries` — declared
  by this slice as a plain stick-template item.

Tags (jar values measured): mineable/hoe gains the 5 jar members
(flowers, roots, roots_plant, vines, vines_plant — not grass);
mineable/axe gains `glowing_grass`; block+item `flowers` gain
`glowing_flowers` (the jar's whole value list); `climbable` gains
the jar's 6 values (slice-2 sculk tendrils/vines + the glowing
pair). Recorded-not-carried: `inside_step_sound_blocks` and
`sword_efficient` (their jar value lists also name the undeclared
`ice_lily`/`gloomy_grass` blocks, so the families are incomplete
until those slices).

Run from the port root:  python3 tools/carry_glowingveg.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> (template, item, loot kind).
# - glowing_flowers (BushBlock+FACING, flat flower sheet model):
#   pink_petals (PetalsBlock extends BushBlock, FACING-bearing
#   ground flower; its extra flower_amount state rides along,
#   deviation recorded in notes).
# - glowing_grass (BushBlock+WATERLOGGED, cross): hanging_roots
#   (the one bush template whose state set is exactly
#   {waterlogged}; its hang-from-ceiling survival side rides the
#   template, deviation recorded in notes).
# - glowing_roots pair (GrowingPlantHead/Body, grows down):
#   weeping_vines/weeping_vines_plant (slice-2 tendrils precedent,
#   age-only head states).
# - glowing_vines pair (GrowingPlantHead/Body+BERRIES): cave_vines/
#   cave_vines_plant (slice-2 sculk-vines precedent; the head gains
#   the template's berries state, deviation recorded in notes).
BLOCKS = {
    "glowing_flowers": ("minecraft:pink_petals", True, "transform"),
    "glowing_grass": ("minecraft:hanging_roots", True, "transform"),
    "glowing_roots": ("minecraft:weeping_vines", True, "transform"),
    "glowing_roots_plant": ("minecraft:weeping_vines_plant", False, "transform"),
    "glowing_vines": ("minecraft:cave_vines", True, "none"),
    "glowing_vines_plant": ("minecraft:cave_vines_plant", False, "transform"),
}
NEW_ITEMS = ["bloom_berries"]
HOE_BLOCKS = [
    "glowing_flowers", "glowing_roots", "glowing_roots_plant",
    "glowing_vines", "glowing_vines_plant",
]
AXE_BLOCKS = ["glowing_grass"]
CLIMBABLE_BLOCKS = [
    "sculk_tendrils", "sculk_tendrils_plant", "sculk_vines",
    "sculk_vines_plant", "glowing_vines", "glowing_vines_plant",
]


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def validate_against_pin(facts):
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]
    for block, (template, item, _kind) in BLOCKS.items():
        if template not in defaults:
            raise SystemExit(f"template {template} for {block} is not a vanilla block at the pin")
        if item:
            row_item = rows[defaults[template]].get("item")
            if row_item in (None, "minecraft:air"):
                raise SystemExit(f"template {template} for {block} has no item but item=true")
    # Loader verdict evidence: prepared 26.3 vanilla loot files must
    # ship the exact shapes this carry emits.
    for fname, needle in (
        ("weeping_vines", '"minecraft:tool/can_shear"'),
        ("cave_vines_plant", '"minecraft:match_block"'),
        ("seagrass", '"minecraft:tool/can_shear"'),
    ):
        vanilla = (RES / f"data/minecraft/loot_table/blocks/{fname}.json").read_text()
        if needle not in vanilla:
            raise SystemExit(f"prepared 26.3 loot anchor {fname} lacks {needle}")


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
    ench = c.get("predicate", {}).get("predicates", {}).get("minecraft:enchantments", [])
    if any(e.get("enchantments") == "minecraft:silk_touch" for e in ench):
        return "minecraft:tool/can_silk_touch"
    raise SystemExit(f"unrecognised match_tool predicate {c!r}")


def transform_condition(conds):
    if len(conds) != 1:
        raise SystemExit(f"multi-condition loot not handled {conds!r}")
    c = conds[0]
    kind = c.get("condition")
    if kind == "minecraft:match_tool":
        return match_tool_term(c)
    if kind == "minecraft:any_of":
        return {"type": "minecraft:any_of",
                "terms": [match_tool_term(t) for t in c["terms"]]}
    if kind == "minecraft:table_bonus":
        return {"type": "minecraft:table_bonus", "chances": clean(c["chances"]),
                "enchantment": c["enchantment"]}
    if kind == "minecraft:block_state_property":
        return {"type": "minecraft:match_block", "blocks": c["block"],
                "state": {k: v for k, v in c["properties"].items()}}
    if kind == "minecraft:survives_explosion":
        return {"type": "minecraft:survives_explosion"}
    raise SystemExit(f"unrecognised loot condition {c!r}")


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

    for block, (template, item, _kind) in BLOCKS.items():
        decl = {"template": template, "properties": {}, "item": item}
        files[f"data/deeperdarker/horizon/block/{block}.json"] = dump(decl)

    for item in NEW_ITEMS:
        files[f"data/deeperdarker/horizon/item/{item}.json"] = dump(
            {"template": "minecraft:stick"})

    for block, (_template, _item, kind) in BLOCKS.items():
        if kind == "transform":
            raw = json.loads(z.read(f"data/deeperdarker/loot_table/blocks/{block}.json"))
            files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(transform_loot(raw))

    # Mineable tags: preserve-and-append merges onto the shared
    # files (carry_echo owns hoe/axe with the same discipline, so
    # its --check stays green on the merged files).
    files["data/minecraft/tags/block/mineable/hoe.json"] = dump(
        merged_values("data/minecraft/tags/block/mineable/hoe.json", HOE_BLOCKS))
    files["data/minecraft/tags/block/mineable/axe.json"] = dump(
        merged_values("data/minecraft/tags/block/mineable/axe.json", AXE_BLOCKS))

    # Flowers (block+item): the jar's whole value list is just
    # glowing_flowers.
    files["data/minecraft/tags/block/flowers.json"] = dump(
        {"values": ["deeperdarker:glowing_flowers"]})
    files["data/minecraft/tags/item/flowers.json"] = dump(
        {"values": ["deeperdarker:glowing_flowers"]})

    # Climbable: the jar's 6 values, all declared (slice-2 sculk
    # pair + this slice's glowing pair).
    files["data/minecraft/tags/block/climbable.json"] = dump(
        merged_values("data/minecraft/tags/block/climbable.json", CLIMBABLE_BLOCKS))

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
        print(f"carry_glowingveg --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} glowingveg files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
