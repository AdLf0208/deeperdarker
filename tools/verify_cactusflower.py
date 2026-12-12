#!/usr/bin/env python3
"""Independently re-measure the gloomy_cactus/lily_flower carry.

Fails (exit 1) if any census item is missing or undeclared:
- every jar blockstate for the pair has a declaration on the
  expected pin-valid template with an item, no `sounds`, no light
  override (the recorded `blocked(no-measured-light-level)`
  verdict); gloomy_cactus carries no own state properties (its
  `{age}` set rides the cactus template), lily_flower declares
  exactly the own `waterlogged` boolean (no FlowerBlock template
  carries that property in the prepared facts);
- loot: both blocks' survives_explosion self-drop pools
  transformed;
- recipes: exactly 1 jar recipe names either id across every
  recipe subtree in every namespace (the vanilla-namespace
  smelting `minecraft:orange_dye` for gloomy_cactus), carried
  in the mod's own namespace transformed (the packager refuses
  vanilla-namespace recipe files, measured); lily_flower has 0;
- tags: small_flowers (block + item) carry the jar's whole
  lists; createaddition:plants is not carried (the packager
  refuses third-party namespaces, measured this slice); the
  compostables data map is not carried;
- behaviour verdicts re-measured from the jar class table (javap
  signature listing only, no bytecode bodies read): DDBlocks
  registers both blocks as DeferredBlock<Block>; DDItems
  registers LILY_FLOWER as DeferredItem<Item>; GloomyCactusBlock
  extends CactusBlock with canSurvive/getShape/getCollisionShape;
  LilyFlowerBlock extends FlowerBlock with WATERLOGGED,
  mayPlaceOn, getStateForPlacement, getFluidState and NO
  useItemOn; LilyFlowerItem extends ItemNameBlockItem with useOn
  (the item-side piece, distinct from ice_lily's block-side
  blocked useItemOn);
- remaining count: 149 jar blockstates, port declarations now
  149 (143 prior + this pair + the slice-15 remaining-4 three +
  the slice-16 sculk_jaw declaration).
"""
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

BLOCKS = {
    "gloomy_cactus": ("minecraft:cactus", {}),
    "lily_flower": ("minecraft:poppy", {"waterlogged": {"type": "boolean"}}),
}
COMPAT_TAG = "data/createaddition/tags/item/plants.json"


def main():
    errors = []
    z = zipfile.ZipFile(JAR)
    names = z.namelist()
    facts = json.loads((RES / "facts.json").read_text())
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]

    def port_json(rel):
        p = ROOT / rel
        if not p.exists():
            errors.append(f"missing {rel}")
            return {}
        return json.loads(p.read_text())

    for block, (want_template, want_own) in BLOCKS.items():
        if f"assets/deeperdarker/blockstates/{block}.json" not in names:
            errors.append(f"jar has no blockstate for {block}")
        bs = json.loads(z.read(f"assets/deeperdarker/blockstates/{block}.json"))
        if set(bs.get("variants", {})) != {""}:
            errors.append(f"{block}: jar blockstate is not the \"\" form: {bs}")
        decl = port_json(f"data/deeperdarker/horizon/block/{block}.json")
        template = decl.get("template", "")
        if template != want_template:
            errors.append(f"{block}: template {template} != {want_template}")
        if template not in defaults:
            errors.append(f"{block}: template {template} not a pin block")
        elif rows[defaults[template]]["emission"] != 0:
            errors.append(f"{block}: template {template} emission != 0 (light verdict stale)")
        if decl.get("item") is not True:
            errors.append(f"{block}: item {decl.get('item')} != True")
        if set(decl.keys()) - {"template", "item", "wall_block", "properties", "state_properties"}:
            errors.append(f"{block}: declaration carries schema-unknown fields {sorted(decl)}")
        if decl.get("state_properties", {}) != want_own:
            errors.append(f"{block}: state_properties {decl.get('state_properties')} != {want_own}")
        if "sounds" in decl.get("properties", {}):
            errors.append(f"{block}: declaration emits a sounds field")
        if "light" in decl.get("properties", {}):
            errors.append(f"{block}: declaration carries a light override (verdict stale)")

    # Template state sets, re-derived from the prepared facts:
    # cactus carries exactly {age}; poppy carries none, so the
    # jar's {waterlogged} set needs the own-property channel.
    cactus_props = facts["states"][defaults["minecraft:cactus"]][4].get("properties", {})
    if set(cactus_props) != {"age"}:
        errors.append(f"cactus template properties {sorted(cactus_props)} != [age] (verdict stale)")
    poppy_props = facts["states"][defaults["minecraft:poppy"]][4].get("properties", {})
    if "waterlogged" in poppy_props:
        errors.append("poppy template gained waterlogged (verdict stale)")

    # Recipe census re-derived from the jar: every recipe file in
    # every subtree (all namespaces) naming either target id.
    # The verdict is exactly 1: the vanilla-namespace smelting
    # orange_dye for gloomy_cactus; lily_flower has none.
    hits = []
    for n in names:
        if "/recipe/" in n and n.endswith(".json"):
            body = z.read(n).decode()
            if "gloomy_cactus" in body or "lily_flower" in body:
                hits.append(n)
    want_hits = ["data/minecraft/recipe/orange_dye.json"]
    if hits != want_hits:
        errors.append(f"jar recipe census for the pair is {hits}, expected {want_hits} (verdict stale)")
    jar_recipe = json.loads(z.read("data/minecraft/recipe/orange_dye.json"))
    if (jar_recipe.get("type") != "minecraft:smelting"
            or jar_recipe.get("ingredient", {}).get("item") != "deeperdarker:gloomy_cactus"
            or jar_recipe.get("result", {}).get("id") != "minecraft:orange_dye"
            or jar_recipe.get("result", {}).get("count") != 1
            or jar_recipe.get("cookingtime") != 200
            or jar_recipe.get("experience") != 1.0):
        errors.append(f"jar orange_dye recipe changed (verdict stale): {jar_recipe}")
    port_recipe = port_json("data/deeperdarker/recipe/orange_dye_from_gloomy_cactus.json")
    if (ROOT / "data/minecraft/recipe/orange_dye.json").exists():
        errors.append("port wrongly carries the vanilla-namespace recipe path (packager refuses it)")
    if (port_recipe.get("type") != "minecraft:smelting"
            or port_recipe.get("ingredient") != "deeperdarker:gloomy_cactus"
            or port_recipe.get("result", {}).get("id") != "minecraft:orange_dye"
            or port_recipe.get("cookingtime") != 200):
        errors.append(f"port orange_dye recipe shape wrong: {port_recipe}")
    if (ROOT / "data/deeperdarker/recipe/lily_flower.json").exists():
        errors.append("port wrongly carries a recipe file for lily_flower (jar census is 0)")

    # Loot shapes: both survives_explosion self-drops.
    for block in BLOCKS:
        loot = port_json(f"data/deeperdarker/loot_table/blocks/{block}.json")
        try:
            if len(loot["pools"]) != 1:
                raise ValueError(f"{len(loot['pools'])} pools")
            pool = loot["pools"][0]
            if pool.get("condition") != {"type": "minecraft:survives_explosion"}:
                raise ValueError(f"pool condition {pool.get('condition')}")
            if [e.get("name") for e in pool["entries"]] != [f"deeperdarker:{block}"]:
                raise ValueError(f"entries {[e.get('name') for e in pool['entries']]}")
            if pool.get("rolls") != 1:
                raise ValueError(f"rolls {pool.get('rolls')}")
        except (KeyError, IndexError, TypeError, ValueError) as e:
            errors.append(f"{block}: loot shape unparseable: {e} ({loot})")

    # Tags: jar values for this family vs the port tags.
    for rel, want in (
        ("data/minecraft/tags/block/small_flowers.json", ["deeperdarker:lily_flower"]),
        ("data/minecraft/tags/item/small_flowers.json", ["deeperdarker:lily_flower"]),
    ):
        jar_vals = json.loads(z.read(rel))["values"]
        port_vals = port_json(rel).get("values", [])
        if jar_vals != want:
            errors.append(f"jar {rel} values {jar_vals} != {want} (verdict stale)")
        if port_vals != jar_vals:
            errors.append(f"{rel}: port values {port_vals} != jar {jar_vals}")
    compat_vals = json.loads(z.read(COMPAT_TAG))["values"]
    want_compat = ["deeperdarker:gloomy_cactus", "deeperdarker:gloomy_grass",
                   "deeperdarker:sculk_vines", "deeperdarker:sculk_tendrils"]
    if compat_vals != want_compat:
        errors.append(f"jar {COMPAT_TAG} values {compat_vals} != {want_compat} (verdict stale)")
    if (ROOT / COMPAT_TAG).exists():
        errors.append("port wrongly carries the createaddition compat tag (packager refuses third-party namespaces)")
    if (ROOT / "data/neoforge/data_maps/item/compostables.json").exists():
        errors.append("port wrongly carries the neoforge compostables data map (recorded-not-carried)")
    compost = json.loads(z.read("data/neoforge/data_maps/item/compostables.json"))["values"]
    if compost.get("deeperdarker:gloomy_cactus", {}).get("chance") != 0.5 \
            or compost.get("deeperdarker:lily_flower", {}).get("chance") != 0.65:
        errors.append("jar compostables chances for the pair changed (verdict stale)")

    # Behaviour verdicts, re-measured from the jar class table
    # (javap signature listing only, no bytecode bodies read).
    with tempfile.TemporaryDirectory(prefix="ddcactusflower") as td:
        members = ["com/kyanite/deeperdarker/content/DDBlocks.class",
                   "com/kyanite/deeperdarker/content/DDItems.class",
                   "com/kyanite/deeperdarker/content/blocks/vegetation/GloomyCactusBlock.class",
                   "com/kyanite/deeperdarker/content/blocks/vegetation/LilyFlowerBlock.class",
                   "com/kyanite/deeperdarker/content/items/LilyFlowerItem.class"]
        subprocess.run(["jar", "xf", str(JAR.resolve())] + members,
                       cwd=td, check=True, capture_output=True)

        def javap(cls):
            return subprocess.run(
                ["javap", "-p", "-classpath", td, cls],
                capture_output=True, text=True).stdout

        out = javap("com.kyanite.deeperdarker.content.DDBlocks")
        for field in ("GLOOMY_CACTUS", "LILY_FLOWER"):
            needle = ("DeferredBlock<net.minecraft.world.level.block.Block> "
                      f"{field};")
            if needle not in out:
                errors.append(f"DDBlocks.{field} is not DeferredBlock<Block> (behaviour verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.DDItems")
        if "DeferredItem<net.minecraft.world.item.Item> LILY_FLOWER;" not in out:
            errors.append("DDItems.LILY_FLOWER is not DeferredItem<Item> (verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.vegetation.GloomyCactusBlock")
        if "extends net.minecraft.world.level.block.CactusBlock" not in out:
            errors.append("GloomyCactusBlock does not extend CactusBlock (verdict stale)")
        for method in ("canSurvive", "getShape", "getCollisionShape"):
            if method not in out:
                errors.append(f"GloomyCactusBlock lost {method} (verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.vegetation.LilyFlowerBlock")
        if "extends net.minecraft.world.level.block.FlowerBlock" not in out:
            errors.append("LilyFlowerBlock does not extend FlowerBlock (verdict stale)")
        if "BooleanProperty WATERLOGGED;" not in out:
            errors.append("LilyFlowerBlock lost BooleanProperty WATERLOGGED (verdict stale)")
        for method in ("mayPlaceOn", "getStateForPlacement", "getFluidState"):
            if method not in out:
                errors.append(f"LilyFlowerBlock lost {method} (verdict stale)")
        if "useItemOn" in out:
            errors.append("LilyFlowerBlock gained useItemOn (item-side verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.items.LilyFlowerItem")
        if "extends net.minecraft.world.item.ItemNameBlockItem" not in out:
            errors.append("LilyFlowerItem does not extend ItemNameBlockItem (verdict stale)")
        if "useOn" not in out:
            errors.append("LilyFlowerItem lost useOn (verdict stale)")

    # Remaining count: 149 jar blockstates; declarations now 149.
    jar_bs = sorted(Path(n).stem for n in names
                    if n.startswith("assets/deeperdarker/blockstates/") and n.endswith(".json"))
    declared = sorted(p.stem for p in (ROOT / "data/deeperdarker/horizon/block").glob("*.json"))
    if len(jar_bs) != 149:
        errors.append(f"jar blockstate count {len(jar_bs)} != 149 (verdict stale)")
    if len(declared) != 149:
        errors.append(f"port declared count {len(declared)} != 149 (143 prior + this pair + the slice-15 remaining-4 three + the slice-16 sculk_jaw declaration)")
    if "sculk_jaw" not in declared:
        errors.append("sculk_jaw undeclared (slice 16 carries its declaration piece)")

    if errors:
        print("verify_cactusflower FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("verify_cactusflower OK: 2 blocks (cactus template {age}; poppy + own waterlogged boolean), "
          "exactly 1 jar recipe re-derived (minecraft:orange_dye smelting carried in own namespace as orange_dye_from_gloomy_cactus; lily_flower 0), "
          "survives-explosion loot transformed for both, small_flowers tags complete per jar, createaddition compat recorded-not-carried (packager refuses third-party namespaces), "
          "compostables data map not carried, CactusBlock/FlowerBlock/WATERLOGGED/LilyFlowerItem-useOn signatures re-measured, "
          "declared 149/149 (slice 16 carries sculk_jaw's declaration; its BE pieces stay blocked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
