#!/usr/bin/env python3
"""Independently re-measure the lite-block carry against the jar.

Fails (exit 1) if any census item is missing or undeclared:
- every jar lite blockstate (both) has a declaration on the
  deepslate template with an item, no `sounds`, no light override
  (the recorded `blocked(no-measured-light-level)` verdict);
- the standalone `lite` item is declared (stick template): the jar
  registers it in DDItems with an item model and a lang name;
- recipes: exactly 3 jar recipes name a lite id across every recipe
  subtree (bordered cross, 2x2 lite_block, shapeless lite), each
  port file pattern/result-equal to the jar and plain-string;
- loot: both blocks' jar self-drop tables transformed; the
  enriched_gloomslate_bricks table (slice 7's simplified self-drop,
  now that `lite` is declared) transformed to the jar shape;
- tags: pickaxe carries bordered_lite_block (jar value) and does
  not carry lite_block (jar-exact absence);
- behaviour verdicts re-measured from the jar class table (javap
  signature listing only, no bytecode bodies read): DDBlocks
  registers both blocks as DeferredBlock<Block>, DDItems registers
  LITE as DeferredItem<Item>, and no dedicated *Lite* class exists.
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

BLOCKS = ["lite_block", "bordered_lite_block"]
RECIPES = ["bordered_lite_block", "lite", "lite_block"]


def main():
    errors = []
    z = zipfile.ZipFile(JAR)
    facts = json.loads((RES / "facts.json").read_text())
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]

    def port_json(rel):
        p = ROOT / rel
        if not p.exists():
            errors.append(f"missing {rel}")
            return {}
        return json.loads(p.read_text())

    for block in BLOCKS:
        if f"assets/deeperdarker/blockstates/{block}.json" not in z.namelist():
            errors.append(f"jar has no blockstate for {block}")
        bs = json.loads(z.read(f"assets/deeperdarker/blockstates/{block}.json"))
        if set(bs.get("variants", {})) != {""}:
            errors.append(f"{block}: jar blockstate is not the \"\" cube form: {bs}")
        model = json.loads(z.read(f"assets/deeperdarker/models/block/{block}.json"))
        if model.get("parent") != "minecraft:block/cube_all":
            errors.append(f"{block}: jar model parent {model.get('parent')} != cube_all")
        decl = port_json(f"data/deeperdarker/horizon/block/{block}.json")
        template = decl.get("template", "")
        if template != "minecraft:deepslate":
            errors.append(f"{block}: template {template} != minecraft:deepslate")
        if template not in defaults:
            errors.append(f"{block}: template {template} not a pin block")
        elif rows[defaults[template]]["emission"] != 0:
            errors.append(f"{block}: template {template} emission != 0 (light verdict stale)")
        if decl.get("item") is not True:
            errors.append(f"{block}: item {decl.get('item')} != True")
        if set(decl.keys()) - {"template", "item", "wall_block", "properties"}:
            errors.append(f"{block}: declaration carries schema-unknown fields {sorted(decl)}")
        if "sounds" in decl.get("properties", {}):
            errors.append(f"{block}: declaration emits a sounds field")
        if "light" in decl.get("properties", {}):
            errors.append(f"{block}: declaration carries a light override (verdict stale)")

    # The standalone lite item: jar item model + lang + DDItems
    # registration (below) census it as a declared item.
    if "assets/deeperdarker/models/item/lite.json" not in z.namelist():
        errors.append("jar has no item model for lite")
    else:
        m = json.loads(z.read("assets/deeperdarker/models/item/lite.json"))
        if m.get("parent") != "minecraft:item/generated":
            errors.append(f"lite: jar item model parent {m.get('parent')} != item/generated")
    lang_jar = json.loads(z.read("assets/deeperdarker/lang/en_us.json"))
    if lang_jar.get("item.deeperdarker.lite") != "Lite":
        errors.append(f"jar lang item.deeperdarker.lite != 'Lite': {lang_jar.get('item.deeperdarker.lite')}")
    item_decl = port_json("data/deeperdarker/horizon/item/lite.json")
    if item_decl.get("template") != "minecraft:stick":
        errors.append(f"lite: template {item_decl.get('template')} != minecraft:stick")

    # Recipe census re-derived from the jar: every recipe file in
    # every subtree naming a lite id must be one of the 3 carried.
    hits = []
    for n in z.namelist():
        if n.startswith("data/deeperdarker/recipe/") and n.endswith(".json"):
            body = z.read(n).decode()
            if any(b in body for b in BLOCKS + ["deeperdarker:lite\""]):
                hits.append(n)
    expected_hits = sorted(f"data/deeperdarker/recipe/{r}.json" for r in RECIPES)
    if sorted(hits) != expected_hits:
        errors.append(f"jar lite recipe census {sorted(hits)} != expected {expected_hits}")

    def ingredient(v):
        if isinstance(v, str):
            return v
        if "item" in v:
            return v["item"]
        if "tag" in v:
            return "#" + v["tag"]
        raise ValueError(v)

    for recipe in RECIPES:
        raw = json.loads(z.read(f"data/deeperdarker/recipe/{recipe}.json"))
        port = port_json(f"data/deeperdarker/recipe/{recipe}.json")
        if port.get("type") != raw.get("type"):
            errors.append(f"{recipe}: type {port.get('type')} != jar {raw.get('type')}")
        if port.get("pattern") != raw.get("pattern"):
            errors.append(f"{recipe}: pattern {port.get('pattern')} != jar {raw.get('pattern')}")
        if port.get("key") != ({k: ingredient(v) for k, v in raw["key"].items()}
                                if "key" in raw else None):
            errors.append(f"{recipe}: key {port.get('key')} != jar flattened")
        if port.get("ingredients") != ([ingredient(i) for i in raw["ingredients"]]
                                        if "ingredients" in raw else None):
            errors.append(f"{recipe}: ingredients {port.get('ingredients')} != jar flattened")
        jar_result = dict(raw.get("result", {}))
        if jar_result.get("count", 1) == 1:
            jar_result.pop("count", None)
        if port.get("result") != jar_result:
            errors.append(f"{recipe}: result {port.get('result')} != jar {jar_result}")
        # Plain-string discipline: no {"item": ...} objects remain.
        if '"item":' in json.dumps(port.get("key", {})) or \
                any(isinstance(i, dict) for i in port.get("ingredients", [])):
            errors.append(f"{recipe}: ingredient objects remain (not plain strings)")

    # Loot shapes.
    for block in BLOCKS:
        loot = port_json(f"data/deeperdarker/loot_table/blocks/{block}.json")
        try:
            pool = loot["pools"][0]
            if len(loot["pools"]) != 1:
                raise ValueError(f"{len(loot['pools'])} pools")
            if pool.get("condition") != {"type": "minecraft:survives_explosion"}:
                raise ValueError(f"pool condition {pool.get('condition')}")
            names = [e.get("name") for e in pool["entries"]]
            if names != [f"deeperdarker:{block}"]:
                raise ValueError(f"entries name {names}")
            if pool.get("rolls") != 1:
                raise ValueError(f"rolls {pool.get('rolls')}")
        except (KeyError, IndexError, TypeError, ValueError) as e:
            errors.append(f"{block}: loot shape unparseable: {e} ({loot})")

    # Enriched bricks: the jar table transformed (slice 7's
    # simplified self-drop superseded now that lite is declared).
    loot = port_json("data/deeperdarker/loot_table/blocks/enriched_gloomslate_bricks.json")
    try:
        pools = loot["pools"]
        if len(pools) != 2:
            raise ValueError(f"{len(pools)} pools")
        n0 = [e.get("name") for e in pools[0]["entries"]]
        if n0 != ["deeperdarker:cobbled_gloomslate"]:
            raise ValueError(f"pool 0 names {n0}")
        entries2 = pools[1]["entries"]
        if entries2[0] != {"type": "minecraft:empty", "weight": 4} or \
                entries2[1].get("name") != "deeperdarker:lite" or \
                entries2[1].get("type") != "minecraft:item":
            raise ValueError(f"pool 1 entries {entries2}")
    except (KeyError, IndexError, TypeError, ValueError) as e:
        errors.append(f"enriched_gloomslate_bricks: loot shape unparseable: {e} ({loot})")

    # Tags: jar pickaxe values for this family vs the port tag.
    jar_pick = json.loads(z.read("data/minecraft/tags/block/mineable/pickaxe.json"))["values"]
    port_pick = port_json("data/minecraft/tags/block/mineable/pickaxe.json").get("values", [])
    if "deeperdarker:bordered_lite_block" not in jar_pick:
        errors.append("jar pickaxe tag lacks bordered_lite_block (verdict stale)")
    if "deeperdarker:bordered_lite_block" not in port_pick:
        errors.append("port pickaxe tag lacks bordered_lite_block")
    if "deeperdarker:lite_block" in jar_pick:
        errors.append("jar pickaxe tag gained lite_block (verdict stale)")
    if "deeperdarker:lite_block" in port_pick:
        errors.append("port pickaxe tag wrongly carries lite_block (jar: absent)")

    # Behaviour verdicts, re-measured from the jar class table
    # (javap signature listing only, no bytecode bodies read).
    if any("Lite" in n for n in z.namelist() if n.endswith(".class")):
        errors.append("jar gained a dedicated *Lite* class (behaviour verdict stale)")
    with tempfile.TemporaryDirectory(prefix="ddlite") as td:
        members = ["com/kyanite/deeperdarker/content/DDBlocks.class",
                   "com/kyanite/deeperdarker/content/DDItems.class"]
        subprocess.run(["jar", "xf", str(JAR.resolve())] + members,
                       cwd=td, check=True, capture_output=True)

        def javap(cls):
            return subprocess.run(
                ["javap", "-p", "-classpath", td, cls],
                capture_output=True, text=True).stdout

        out = javap("com.kyanite.deeperdarker.content.DDBlocks")
        for field in ("LITE_BLOCK", "BORDERED_LITE_BLOCK"):
            needle = ("DeferredBlock<net.minecraft.world.level.block.Block> "
                      f"{field};")
            if needle not in out:
                errors.append(f"DDBlocks.{field} is not DeferredBlock<Block> (behaviour verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.DDItems")
        if "DeferredItem<net.minecraft.world.item.Item> LITE;" not in out:
            errors.append("DDItems.LITE is not DeferredItem<Item> (lite census stale)")

    if errors:
        print("verify_liteblocks FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"verify_liteblocks OK: {len(BLOCKS)} blocks, lite item, "
          f"3 recipes in jar (all subtrees), 2 transformed loot tables + "
          f"enriched_gloomslate_bricks transformed, pickaxe tag per jar, "
          f"plain Block/Item registrations re-measured (no *Lite* class), "
          f"no light override (blocked(no-measured-light-level))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
