#!/usr/bin/env python3
"""Carry the gloomslate dressed-stone family from the jar (slice 6).

Source: the 1.4.1 jar's blockstates/recipes/loot/lang for the dressed
gloomslate set: the gloomslate/cobbled/polished/brick variant forms
plus the cut/smooth/tiles/chiseled bases and their variants (26 new
blockstates measured; the four bases gloomslate, cobbled_gloomslate,
polished_gloomslate, gloomslate_bricks were declared in slice 1).

Validated against the pin BEFORE anything is written (slices 3-5
lesson: an invalid block field crashes the client at load):
- every template must be a vanilla block in the prepared 26.3 facts,
  and its gameplay row must carry an item;
- no `sounds` field is emitted at all (the pin requires a block id
  there; the templates supply their own sounds);
- only closed-schema fields are emitted (`template`, `item`,
  `properties`).

Recipes are transformed from the jar to the 26.3 shape (ingredients
as plain strings). Verdicts per form, measured before carrying:
- `minecraft:crafting_shaped`: carried (25, plus the 2 shaped base
  recipes already in the port from slice 1 stay untouched);
- `minecraft:stonecutting`: carried (46). The pin loader accepts
  this type in a package: prepared 26.3 vanilla data ships
  `{"type":"minecraft:stonecutting","ingredient":"<plain id>",...}`
  (e.g. andesite_slab_from_andesite_stonecutting) and the pin's
  crafting loader registers that type (crates/horizon-client/src/
  crafting.rs, stations.rs Stonecutting parse);
- `minecraft:smelting`: carried (2: gloomslate from cobbled and
  smooth_gloomslate from gloomslate, both 200t plain-string form,
  the vanilla 26.3 smelting shape).
The jar's Mekanism/Create compatibility crushing/enriching recipes
for this family (57 files under compatibility/) are not carried:
their types are other mods' machine types, recorded in notes.md.

Loot is simplified self-drop (singular 26.3 `condition`), matching
the slices 1-5 precedent; the jar's slab half-state loot condition
is dropped (recorded deviation in notes.md).

Run from the port root:  python3 tools/carry_dressed.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# block id -> template. All item=true. Validated below.
BLOCKS = {
    "gloomslate_slab": "minecraft:deepslate_brick_slab",
    "gloomslate_stairs": "minecraft:deepslate_brick_stairs",
    "gloomslate_wall": "minecraft:deepslate_brick_wall",
    "cobbled_gloomslate_slab": "minecraft:deepslate_brick_slab",
    "cobbled_gloomslate_stairs": "minecraft:deepslate_brick_stairs",
    "cobbled_gloomslate_wall": "minecraft:deepslate_brick_wall",
    "polished_gloomslate_slab": "minecraft:deepslate_brick_slab",
    "polished_gloomslate_stairs": "minecraft:deepslate_brick_stairs",
    "polished_gloomslate_wall": "minecraft:deepslate_brick_wall",
    "gloomslate_brick_slab": "minecraft:deepslate_brick_slab",
    "gloomslate_brick_stairs": "minecraft:deepslate_brick_stairs",
    "gloomslate_brick_wall": "minecraft:deepslate_brick_wall",
    "gloomslate_brick_fence": "minecraft:nether_brick_fence",
    "cut_gloomslate": "minecraft:deepslate",
    "cut_gloomslate_slab": "minecraft:deepslate_brick_slab",
    "cut_gloomslate_stairs": "minecraft:deepslate_brick_stairs",
    "cut_gloomslate_wall": "minecraft:deepslate_brick_wall",
    "smooth_gloomslate": "minecraft:deepslate",
    "smooth_gloomslate_slab": "minecraft:deepslate_brick_slab",
    "smooth_gloomslate_stairs": "minecraft:deepslate_brick_stairs",
    "smooth_gloomslate_wall": "minecraft:deepslate_brick_wall",
    "gloomslate_tiles": "minecraft:deepslate",
    "gloomslate_tile_slab": "minecraft:deepslate_brick_slab",
    "gloomslate_tile_stairs": "minecraft:deepslate_brick_stairs",
    "gloomslate_tile_wall": "minecraft:deepslate_brick_wall",
    "chiseled_gloomslate": "minecraft:deepslate",
}

SHAPED = [
    "chiseled_gloomslate", "cobbled_gloomslate_slab",
    "cobbled_gloomslate_stairs", "cobbled_gloomslate_wall",
    "cut_gloomslate", "cut_gloomslate_slab", "cut_gloomslate_stairs",
    "cut_gloomslate_wall", "gloomslate_brick_fence",
    "gloomslate_brick_slab", "gloomslate_brick_stairs",
    "gloomslate_brick_wall", "gloomslate_slab", "gloomslate_stairs",
    "gloomslate_tile_slab", "gloomslate_tile_stairs",
    "gloomslate_tile_wall", "gloomslate_tiles", "gloomslate_wall",
    "polished_gloomslate_slab", "polished_gloomslate_stairs",
    "polished_gloomslate_wall", "smooth_gloomslate_slab",
    "smooth_gloomslate_stairs", "smooth_gloomslate_wall",
]

STONECUTTING = [
    "chiseled_gloomslate_from_cobbled_gloomslate_stonecutting",
    "chiseled_gloomslate_from_gloomslate_bricks_stonecutting",
    "cobbled_gloomslate_slab_from_cobbled_gloomslate_stonecutting",
    "cobbled_gloomslate_stairs_from_cobbled_gloomslate_stonecutting",
    "cobbled_gloomslate_wall_from_cobbled_gloomslate_stonecutting",
    "cut_gloomslate_slab_from_cut_gloomslate_stonecutting",
    "cut_gloomslate_slab_from_smooth_gloomslate_stonecutting",
    "cut_gloomslate_stairs_from_cut_gloomslate_stonecutting",
    "cut_gloomslate_stairs_from_smooth_gloomslate_stonecutting",
    "cut_gloomslate_wall_from_cut_gloomslate_stonecutting",
    "cut_gloomslate_wall_from_smooth_gloomslate_stonecutting",
    "gloomslate_brick_slab_from_cobbled_gloomslate_stonecutting",
    "gloomslate_brick_slab_from_gloomslate_bricks_stonecutting",
    "gloomslate_brick_slab_from_polished_gloomslate_stonecutting",
    "gloomslate_brick_stairs_from_cobbled_gloomslate_stonecutting",
    "gloomslate_brick_stairs_from_gloomslate_bricks_stonecutting",
    "gloomslate_brick_stairs_from_polished_gloomslate_stonecutting",
    "gloomslate_brick_wall_from_cobbled_gloomslate_stonecutting",
    "gloomslate_brick_wall_from_gloomslate_bricks_stonecutting",
    "gloomslate_brick_wall_from_polished_gloomslate_stonecutting",
    "gloomslate_bricks_from_cobbled_gloomslate_stonecutting",
    "gloomslate_bricks_from_polished_gloomslate_stonecutting",
    "gloomslate_slab_from_gloomslate_stonecutting",
    "gloomslate_stairs_from_gloomslate_stonecutting",
    "gloomslate_tile_slab_from_cobbled_gloomslate_stonecutting",
    "gloomslate_tile_slab_from_gloomslate_tiles_stonecutting",
    "gloomslate_tile_slab_from_polished_gloomslate_stonecutting",
    "gloomslate_tile_stairs_from_cobbled_gloomslate_stonecutting",
    "gloomslate_tile_stairs_from_gloomslate_tiles_stonecutting",
    "gloomslate_tile_stairs_from_polished_gloomslate_stonecutting",
    "gloomslate_tile_wall_from_cobbled_gloomslate_stonecutting",
    "gloomslate_tile_wall_from_gloomslate_tiles_stonecutting",
    "gloomslate_tile_wall_from_polished_gloomslate_stonecutting",
    "gloomslate_tiles_from_cobbled_gloomslate_stonecutting",
    "gloomslate_tiles_from_polished_gloomslate_stonecutting",
    "gloomslate_wall_from_gloomslate_stonecutting",
    "polished_gloomslate_from_cobbled_gloomslate_stonecutting",
    "polished_gloomslate_slab_from_cobbled_gloomslate_stonecutting",
    "polished_gloomslate_slab_from_polished_gloomslate_stonecutting",
    "polished_gloomslate_stairs_from_cobbled_gloomslate_stonecutting",
    "polished_gloomslate_stairs_from_polished_gloomslate_stonecutting",
    "polished_gloomslate_wall_from_cobbled_gloomslate_stonecutting",
    "polished_gloomslate_wall_from_polished_gloomslate_stonecutting",
    "smooth_gloomslate_slab_from_smooth_gloomslate_stonecutting",
    "smooth_gloomslate_stairs_from_smooth_gloomslate_stonecutting",
    "smooth_gloomslate_wall_from_smooth_gloomslate_stonecutting",
]

SMELTING = ["gloomslate", "smooth_gloomslate"]


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def validate_against_pin():
    facts = json.loads((RES / "facts.json").read_text())
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]
    for block, template in BLOCKS.items():
        if template not in defaults:
            raise SystemExit(f"template {template} for {block} is not a vanilla block at the pin")
        row_item = rows[defaults[template]].get("item")
        if row_item in (None, "minecraft:air"):
            raise SystemExit(f"template {template} for {block} has no item but item=true")
    # Stonecutting verdict evidence: the prepared vanilla data must
    # ship the plain-string form this carry emits.
    vanilla = json.loads((RES / "data/minecraft/recipe/andesite_slab_from_andesite_stonecutting.json").read_text())
    if vanilla.get("type") != "minecraft:stonecutting" or not isinstance(vanilla.get("ingredient"), str):
        raise SystemExit("prepared 26.3 stonecutting shape differs from the assumed plain-string form")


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
    if t == "minecraft:smelting":
        out = {"type": t}
        for k in ("category", "cookingtime", "experience"):
            if k in data:
                out[k] = data[k]
        out["ingredient"] = ingredient(data["ingredient"])
        out["result"] = result_of(data["result"])
        order = ["type", "category", "cookingtime", "experience", "ingredient", "result"]
        return {k: out[k] for k in order if k in out}
    raise SystemExit(f"uncarryable recipe type {t}")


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

    for block, template in BLOCKS.items():
        decl = {"template": template, "properties": {}, "item": True}
        files[f"data/deeperdarker/horizon/block/{block}.json"] = dump(decl)

    for recipe in SHAPED + STONECUTTING + SMELTING:
        raw = json.loads(z.read(f"data/deeperdarker/recipe/{recipe}.json"))
        files[f"data/deeperdarker/recipe/{recipe}.json"] = dump(transform_recipe(raw))

    for block in BLOCKS:
        files[f"data/deeperdarker/loot_table/blocks/{block}.json"] = dump(
            self_drop(f"deeperdarker:{block}"))

    # Merge into the pickaxe tag keeping carry_temple's sorted-union
    # order so its --check stays green.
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
        print(f"carry_dressed --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} dressed-stone files (templates validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
