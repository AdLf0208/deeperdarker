#!/usr/bin/env python3
"""Independently re-measure the gloomy_sculk/soundproof_glass carry.

Fails (exit 1) if any census item is missing or undeclared:
- every jar blockstate for the pair (both) has a declaration on the
  expected pin-valid template with an item, no `sounds`, no light
  override (the recorded `blocked(no-measured-light-level)` verdict);
- loot: gloomy_sculk's single silk-touch-gated self-drop pool
  transformed (no else pool, the prepared vanilla sculk shape);
  soundproof_glass's survives_explosion self-drop transformed;
- recipes: exactly 1 crafting recipe names soundproof_glass across
  every recipe subtree (shaped cross, port file pattern/result-
  equal and plain-string); gloomy_sculk's only recipe-subtree hit
  is the pneumaticcraft heat-properties compat file
  (recorded-not-carried: no port file, 0 pin hits for the type);
- tags: hoe carries gloomy_sculk (jar value); impermeable and
  occludes_vibration_signals carry soundproof_glass (jar value
  lists exactly that one id); c:glass_blocks block+item likewise;
- behaviour verdicts re-measured from the jar class table (javap
  signature listing only, no bytecode bodies read): DDBlocks
  registers both blocks as DeferredBlock<Block>, no *Soundproof*
  class exists, GloomySculkBlock extends SculkBlock and implements
  BonemealableBlock + SculkBehaviour with performBonemeal;
- remaining count: 149 jar blockstates, port declarations now
  149 (139 prior + this pair + the slice-13 grasslily pair +
  the slice-14 cactusflower pair + the slice-15 remaining-4
  three + the slice-16 sculk_jaw declaration).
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
PIN_CRATES = ROOT.parents[1] / "ports" / "_shared" / "pins" / "horizon-11cd443" / "crates"

BLOCKS = {"gloomy_sculk": "minecraft:sculk", "soundproof_glass": "minecraft:glass"}
RECIPES = ["soundproof_glass"]
COMPAT_RECIPE = ("data/deeperdarker/recipe/compatibility/pneumaticcraft/"
                 "block_heat_properties/deeperdarker/gloomy_geyser.json")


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

    for block, want_template in BLOCKS.items():
        if f"assets/deeperdarker/blockstates/{block}.json" not in names:
            errors.append(f"jar has no blockstate for {block}")
        bs = json.loads(z.read(f"assets/deeperdarker/blockstates/{block}.json"))
        if set(bs.get("variants", {})) != {""}:
            errors.append(f"{block}: jar blockstate is not the \"\" cube form: {bs}")
        model = json.loads(z.read(f"assets/deeperdarker/models/block/{block}.json"))
        if model.get("parent") != "minecraft:block/cube_all":
            errors.append(f"{block}: jar model parent {model.get('parent')} != cube_all")
        if block == "soundproof_glass" and model.get("render_type") != "minecraft:translucent":
            errors.append(f"soundproof_glass: jar model render_type {model.get('render_type')} != translucent")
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
        if set(decl.keys()) - {"template", "item", "wall_block", "properties"}:
            errors.append(f"{block}: declaration carries schema-unknown fields {sorted(decl)}")
        if "sounds" in decl.get("properties", {}):
            errors.append(f"{block}: declaration emits a sounds field")
        if "light" in decl.get("properties", {}):
            errors.append(f"{block}: declaration carries a light override (verdict stale)")

    # Recipe census re-derived from the jar: every recipe file in
    # every subtree naming a target id.
    hits = {}
    for n in names:
        if n.startswith("data/deeperdarker/recipe/") and n.endswith(".json"):
            body = z.read(n).decode()
            for b in BLOCKS:
                if b in body:
                    hits.setdefault(b, []).append(n)
    if sorted(hits.get("soundproof_glass", [])) != \
            [f"data/deeperdarker/recipe/{r}.json" for r in RECIPES]:
        errors.append(f"jar soundproof recipe census {hits.get('soundproof_glass')} != expected 1 shaped")
    if hits.get("gloomy_sculk", []) != [COMPAT_RECIPE]:
        errors.append(f"jar gloomy_sculk recipe census {hits.get('gloomy_sculk')} != compat file only")
    else:
        compat = json.loads(z.read(COMPAT_RECIPE))
        if compat.get("type") != "pneumaticcraft:heat_properties":
            errors.append(f"compat recipe type {compat.get('type')} != pneumaticcraft:heat_properties")
        if compat.get("transforms", {}).get("cold") != "deeperdarker:gloomy_sculk":
            errors.append(f"compat transforms {compat.get('transforms')} does not name gloomy_sculk as cold")
    if (ROOT / "data/deeperdarker/recipe/compatibility/pneumaticcraft/"
            "block_heat_properties/deeperdarker/gloomy_geyser.json").exists():
        errors.append("port wrongly carries the pneumaticcraft compat recipe file")
    grep = subprocess.run(["grep", "-rn", "heat_properties", str(PIN_CRATES)],
                          capture_output=True, text=True)
    if grep.returncode == 0 and grep.stdout.strip():
        errors.append(f"pin crates gained heat_properties hits: {grep.stdout[:300]}")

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
        if '"item":' in json.dumps(port.get("key", {})) or \
                any(isinstance(i, dict) for i in port.get("ingredients", [])):
            errors.append(f"{recipe}: ingredient objects remain (not plain strings)")

    # Loot shapes.
    loot = port_json("data/deeperdarker/loot_table/blocks/gloomy_sculk.json")
    try:
        if len(loot["pools"]) != 1:
            raise ValueError(f"{len(loot['pools'])} pools (jar has exactly 1, no else pool)")
        pool = loot["pools"][0]
        if pool.get("condition") != "minecraft:tool/can_silk_touch":
            raise ValueError(f"pool condition {pool.get('condition')}")
        if [e.get("name") for e in pool["entries"]] != ["deeperdarker:gloomy_sculk"]:
            raise ValueError(f"entries {[e.get('name') for e in pool['entries']]}")
        if pool.get("rolls") != 1:
            raise ValueError(f"rolls {pool.get('rolls')}")
    except (KeyError, IndexError, TypeError, ValueError) as e:
        errors.append(f"gloomy_sculk: loot shape unparseable: {e} ({loot})")

    loot = port_json("data/deeperdarker/loot_table/blocks/soundproof_glass.json")
    try:
        pool = loot["pools"][0]
        if len(loot["pools"]) != 1:
            raise ValueError(f"{len(loot['pools'])} pools")
        if pool.get("condition") != {"type": "minecraft:survives_explosion"}:
            raise ValueError(f"pool condition {pool.get('condition')}")
        if [e.get("name") for e in pool["entries"]] != ["deeperdarker:soundproof_glass"]:
            raise ValueError(f"entries {[e.get('name') for e in pool['entries']]}")
        if pool.get("rolls") != 1:
            raise ValueError(f"rolls {pool.get('rolls')}")
    except (KeyError, IndexError, TypeError, ValueError) as e:
        errors.append(f"soundproof_glass: loot shape unparseable: {e} ({loot})")

    # Tags: jar values for this family vs the port tags.
    jar_hoe = json.loads(z.read("data/minecraft/tags/block/mineable/hoe.json"))["values"]
    port_hoe = port_json("data/minecraft/tags/block/mineable/hoe.json").get("values", [])
    if "deeperdarker:gloomy_sculk" not in jar_hoe:
        errors.append("jar hoe tag lacks gloomy_sculk (verdict stale)")
    if "deeperdarker:gloomy_sculk" not in port_hoe:
        errors.append("port hoe tag lacks gloomy_sculk")
    for rel, jar_rel in (
        ("data/minecraft/tags/block/impermeable.json",
         "data/minecraft/tags/block/impermeable.json"),
        ("data/minecraft/tags/block/occludes_vibration_signals.json",
         "data/minecraft/tags/block/occludes_vibration_signals.json"),
        ("data/c/tags/block/glass_blocks.json", "data/c/tags/block/glass_blocks.json"),
        ("data/c/tags/item/glass_blocks.json", "data/c/tags/item/glass_blocks.json"),
    ):
        jar_vals = json.loads(z.read(jar_rel))["values"]
        port_vals = port_json(rel).get("values", [])
        if jar_vals != ["deeperdarker:soundproof_glass"]:
            errors.append(f"jar {jar_rel} values {jar_vals} != [soundproof_glass] (verdict stale)")
        if port_vals != jar_vals:
            errors.append(f"{rel}: port values {port_vals} != jar {jar_vals}")

    # Behaviour verdicts, re-measured from the jar class table
    # (javap signature listing only, no bytecode bodies read).
    if any("Soundproof" in n for n in names if n.endswith(".class")):
        errors.append("jar gained a dedicated *Soundproof* class (behaviour verdict stale)")
    if "com/kyanite/deeperdarker/content/blocks/GloomySculkBlock.class" not in names:
        errors.append("jar lost its GloomySculkBlock class (verdict stale)")
    with tempfile.TemporaryDirectory(prefix="ddgloomglass") as td:
        members = ["com/kyanite/deeperdarker/content/DDBlocks.class",
                   "com/kyanite/deeperdarker/content/blocks/GloomySculkBlock.class"]
        subprocess.run(["jar", "xf", str(JAR.resolve())] + members,
                       cwd=td, check=True, capture_output=True)

        def javap(cls):
            return subprocess.run(
                ["javap", "-p", "-classpath", td, cls],
                capture_output=True, text=True).stdout

        out = javap("com.kyanite.deeperdarker.content.DDBlocks")
        for field in ("GLOOMY_SCULK", "SOUNDPROOF_GLASS"):
            needle = ("DeferredBlock<net.minecraft.world.level.block.Block> "
                      f"{field};")
            if needle not in out:
                errors.append(f"DDBlocks.{field} is not DeferredBlock<Block> (behaviour verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.GloomySculkBlock")
        if "extends net.minecraft.world.level.block.SculkBlock" not in out:
            errors.append("GloomySculkBlock does not extend SculkBlock (verdict stale)")
        for iface in ("BonemealableBlock", "SculkBehaviour"):
            if iface not in out:
                errors.append(f"GloomySculkBlock no longer implements {iface} (verdict stale)")
        if "performBonemeal" not in out:
            errors.append("GloomySculkBlock lost performBonemeal (verdict stale)")

    # Remaining count: 149 jar blockstates; declarations now 149
    # (141 after this pair + slice-13 grasslily + slice-14 cactusflower).
    jar_bs = sorted(Path(n).stem for n in names
                    if n.startswith("assets/deeperdarker/blockstates/") and n.endswith(".json"))
    declared = sorted(p.stem for p in (ROOT / "data/deeperdarker/horizon/block").glob("*.json"))
    if len(jar_bs) != 149:
        errors.append(f"jar blockstate count {len(jar_bs)} != 149 (verdict stale)")
    if len(declared) != 149:
        errors.append(f"port declared count {len(declared)} != 149 (139 prior + gloomglass pair + slice-13 grasslily pair + slice-14 cactusflower pair + slice-15 remaining-4 three + slice-16 sculk_jaw declaration)")
    if "sculk_jaw" not in declared:
        errors.append("sculk_jaw undeclared (slice 16 carries its declaration piece)")

    if errors:
        print("verify_gloomglass FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("verify_gloomglass OK: 2 blocks (sculk/glass templates), "
          "1 shaped recipe in jar (soundproof cross), gloomy_sculk silk-only loot "
          "transformed + soundproof survives-explosion loot, hoe/impermeable/"
          "occludes/glass_blocks tags per jar, pneumaticcraft compat recorded-not-"
          "carried (0 pin hits), plain Block registrations + GloomySculkBlock "
          "signatures re-measured, declared 149/149 (slice 16 carries sculk_jaw's declaration; its BE pieces stay blocked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
