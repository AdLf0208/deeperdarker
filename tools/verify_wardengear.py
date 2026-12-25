#!/usr/bin/env python3
"""Independently re-measure the warden/resonarium gear carry against the jar.

Fails (exit 1) if any census item is missing or undeclared:
- every family item (24) has a jar item model and a jar lang key;
- each port item declaration exists, names the expected vanilla template,
  overrides `minecraft:item_model`/`minecraft:item_name` to the family id,
  and carries the upstream numbers: armor points/toughness from
  `DDArmorMaterials` (warden 4/9/7/4 + 4.0; resonarium 3/8/6/3 + 2.0), armor
  durability base 11/16/15/13 times 40/30, tool uses/speed/attack damage from
  `DDTiers` (+5/+3 bonus) and the `incorrect_for_*_tool` tag;
- the recipe census across every jar recipe subtree is exactly the 25
  carried recipes, each port file equal to the 26.3 transform of the jar one
  (plain-string ingredients, no count for a single result);
- every vanilla item tag the jar adds family ids to is merged in the port
  (exact values), and `deeperdarker:scutes` is carried;
- `DDItems` registers each family field with the expected type (javap
  signature listing only, no bytecode bodies read);
- each item has a generated item model, texture and 26.3 item-model file,
  and each armor material an equipment asset with both layer textures.
"""
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"

ARMOR = {
    "warden": {
        "templates": {"helmet": "netherite_helmet", "chestplate": "netherite_chestplate",
                      "leggings": "netherite_leggings", "boots": "netherite_boots"},
        "points": {"helmet": 4, "chestplate": 9, "leggings": 7, "boots": 4},
        "toughness": 4.0,
        "multiplier": 40,
        "enchantment_value": 18,
        "type": "com.kyanite.deeperdarker.content.items.WardenArmorItem",
    },
    "resonarium": {
        "templates": {"helmet": "diamond_helmet", "chestplate": "diamond_chestplate",
                      "leggings": "diamond_leggings", "boots": "diamond_boots"},
        "points": {"helmet": 3, "chestplate": 8, "leggings": 6, "boots": 3},
        "toughness": 2.0,
        "multiplier": 30,
        "enchantment_value": 10,
        "type": "com.kyanite.deeperdarker.content.items.ResonariumArmorItem",
    },
}
BASE_DURABILITY = {"helmet": 11, "chestplate": 16, "leggings": 15, "boots": 13}

TOOLS = {
    "warden": {
        "templates": {"sword": ("netherite_sword", 8.0), "axe": ("netherite_axe", 10.0),
                      "pickaxe": ("netherite_pickaxe", 6.0), "shovel": ("netherite_shovel", 6.5),
                      "hoe": ("netherite_hoe", 0.0)},
        "uses": 2519, "speed": 10.0, "incorrect": "#deeperdarker:incorrect_for_warden_tool",
        "enchantment_value": 18,
    },
    "resonarium": {
        "templates": {"sword": ("diamond_sword", 6.0), "axe": ("diamond_axe", 8.0),
                      "pickaxe": ("diamond_pickaxe", 4.0), "shovel": ("diamond_shovel", 4.5),
                      "hoe": ("diamond_hoe", 0.0)},
        "uses": 1601, "speed": 8.5, "incorrect": "#deeperdarker:incorrect_for_resonarium_tool",
        "enchantment_value": 11,
    },
}

SIMPLE = {
    "reinforced_echo_shard": "echo_shard",
    "resonarium": "amethyst_shard",
    "resonarium_plate": "iron_ingot",
    "soul_elytra": "elytra",
    "sonorous_staff": "stick",
    "ancient_compass": "compass",
}

RECIPE_COUNT = 25
SMITHING_COUNT = 18
# Already declared by earlier slices; their recipes are part of this family's
# craft set (the template duplication recipes).
TEMPLATES = ["warden_upgrade_smithing_template", "resonarium_upgrade_smithing_template"]


def family_ids():
    ids = []
    for material in ("warden", "resonarium"):
        ids += [f"{material}_{piece}" for piece in ARMOR[material]["templates"]]
        ids += [f"{material}_{piece}" for piece in TOOLS[material]["templates"]]
    return ids + list(SIMPLE)


def ingredient(value):
    if isinstance(value, str):
        return value
    if "item" in value:
        return value["item"]
    if "tag" in value:
        return "#" + value["tag"]
    raise ValueError(value)


def transform(data):
    if data["type"] == "minecraft:smithing_transform":
        result = {"id": data["result"]["id"]}
        if data["result"].get("count", 1) != 1:
            result["count"] = data["result"]["count"]
        return {
            "type": data["type"],
            "template": ingredient(data["template"]),
            "base": ingredient(data["base"]),
            "addition": ingredient(data["addition"]),
            "result": result,
        }
    out = {"type": data["type"]}
    for key in ("category", "group", "pattern"):
        if key in data:
            out[key] = data[key]
    if "ingredients" in data:
        out["ingredients"] = [ingredient(i) for i in data["ingredients"]]
    if "key" in data:
        out["key"] = {k: ingredient(v) for k, v in data["key"].items()}
    result = {"id": data["result"]["id"]}
    if data["result"].get("count", 1) != 1:
        result["count"] = data["result"]["count"]
    out["result"] = result
    order = ["type", "category", "group", "key", "ingredients", "pattern", "result"]
    return {k: out[k] for k in order if k in out}


def main():
    errors = []
    archive = zipfile.ZipFile(JAR)
    names = set(archive.namelist())
    lang = json.loads(archive.read("assets/deeperdarker/lang/en_us.json"))

    def port_json(rel):
        path = ROOT / rel
        if not path.exists():
            errors.append(f"missing {rel}")
            return {}
        return json.loads(path.read_text())

    ids = family_ids()
    family = {f"deeperdarker:{name}" for name in ids}
    recipe_family = family | {f"deeperdarker:{name}" for name in TEMPLATES}
    for name in ids:
        if f"assets/deeperdarker/models/item/{name}.json" not in names:
            errors.append(f"jar has no item model for {name}")
        if f"item.deeperdarker.{name}" not in lang:
            errors.append(f"jar lang lacks item.deeperdarker.{name}")
        decl = port_json(f"data/deeperdarker/horizon/item/{name}.json")
        components = decl.get("components", {})
        if components.get("minecraft:item_model") != f"deeperdarker:{name}":
            errors.append(f"{name}: item_model {components.get('minecraft:item_model')}")
        if components.get("minecraft:item_name") != {"translate": f"item.deeperdarker.{name}"}:
            errors.append(f"{name}: item_name {components.get('minecraft:item_name')}")
        port_lang = json.loads((ROOT / "assets/deeperdarker/lang/en_us.json").read_text())
        if port_lang.get(f"item.deeperdarker.{name}") != lang.get(f"item.deeperdarker.{name}"):
            errors.append(f"{name}: port lang differs from the jar")
        # Generated art exists for every declared item.
        for rel in (f"items/{name}.json", f"models/item/{name}.json", f"textures/item/{name}.png"):
            if not (ROOT / "assets/deeperdarker" / rel).exists():
                errors.append(f"{name}: generated asset assets/deeperdarker/{rel} missing")

    for name, template in SIMPLE.items():
        decl = port_json(f"data/deeperdarker/horizon/item/{name}.json")
        if decl.get("template") != f"minecraft:{template}":
            errors.append(f"{name}: template {decl.get('template')} != minecraft:{template}")

    for material, spec in ARMOR.items():
        for piece, template in spec["templates"].items():
            name = f"{material}_{piece}"
            decl = port_json(f"data/deeperdarker/horizon/item/{name}.json")
            if decl.get("template") != f"minecraft:{template}":
                errors.append(f"{name}: template {decl.get('template')} != minecraft:{template}")
            components = decl.get("components", {})
            attributes = components.get("minecraft:attribute_modifiers", [])
            armor = [a["amount"] for a in attributes if a["type"] == "minecraft:armor"]
            if armor != [float(spec["points"][piece])]:
                errors.append(f"{name}: armor {armor} != [{spec['points'][piece]}]")
            toughness = [a["amount"] for a in attributes if a["type"] == "minecraft:armor_toughness"]
            if toughness != [spec["toughness"]]:
                errors.append(f"{name}: toughness {toughness} != [{spec['toughness']}]")
            if components.get("minecraft:max_damage") != BASE_DURABILITY[piece] * spec["multiplier"]:
                errors.append(f"{name}: max_damage {components.get('minecraft:max_damage')}")
            if material == "resonarium":
                # `ResonariumArmorItem.isEnchantable` false: the template's
                # enchantable component is removed.
                if components.get("!minecraft:enchantable") != {}:
                    errors.append(f"{name}: enchantable not removed ({components.get('minecraft:enchantable')})")
            elif components.get("minecraft:enchantable") != {"value": spec["enchantment_value"]}:
                errors.append(f"{name}: enchantable {components.get('minecraft:enchantable')}")
            if components.get("minecraft:equippable", {}).get("asset_id") != f"deeperdarker:{material}":
                errors.append(f"{name}: equippable asset {components.get('minecraft:equippable')}")
        for rel in (f"equipment/{material}.json",
                    f"textures/entity/equipment/humanoid/{material}.png",
                    f"textures/entity/equipment/humanoid_leggings/{material}.png"):
            if not (ROOT / "assets/deeperdarker" / rel).exists():
                errors.append(f"missing generated {rel}")

    for material, spec in TOOLS.items():
        for piece, (template, damage) in spec["templates"].items():
            name = f"{material}_{piece}"
            decl = port_json(f"data/deeperdarker/horizon/item/{name}.json")
            if decl.get("template") != f"minecraft:{template}":
                errors.append(f"{name}: template {decl.get('template')} != minecraft:{template}")
            components = decl.get("components", {})
            attack = [a["amount"] for a in components.get("minecraft:attribute_modifiers", [])
                      if a["type"] == "minecraft:attack_damage"]
            if attack != [damage]:
                errors.append(f"{name}: attack damage {attack} != [{damage}]")
            if components.get("minecraft:max_damage") != spec["uses"]:
                errors.append(f"{name}: max_damage {components.get('minecraft:max_damage')}")
            if components.get("minecraft:enchantable") != {"value": spec["enchantment_value"]}:
                errors.append(f"{name}: enchantable {components.get('minecraft:enchantable')}")
            tool = components.get("minecraft:tool", {})
            for rule in tool.get("rules", []):
                if rule["blocks"].startswith("#minecraft:mineable/") and \
                        rule.get("speed") != spec["speed"]:
                    errors.append(f"{name}: speed {rule.get('speed')} != {spec['speed']}")
            # Swords have no tier rule in vanilla's tool component; every
            # other tool replaces the template's incorrect-for tag.
            if piece != "sword" and \
                    not any(r["blocks"] == spec["incorrect"] for r in tool.get("rules", [])):
                errors.append(f"{name}: tool rules lack {spec['incorrect']}")

    # Recipe census: every jar recipe naming a family id is carried, and the
    # port file is the 26.3 transform of the jar file.
    hits = []
    for name in sorted(names):
        if name.startswith("data/deeperdarker/recipe/") and name.endswith(".json"):
            body = archive.read(name).decode()
            if any(f'"{item}"' in body for item in recipe_family):
                hits.append(name)
    if len(hits) != RECIPE_COUNT:
        errors.append(f"jar family recipe census {len(hits)} != {RECIPE_COUNT}")
    smithing = 0
    for name in hits:
        raw = json.loads(archive.read(name))
        if raw["type"] == "minecraft:smithing_transform":
            smithing += 1
        rel = name.replace("data/deeperdarker/recipe/", "data/deeperdarker/recipe/")
        if port_json(rel) != transform(raw):
            errors.append(f"{name}: port recipe != 26.3 transform of the jar recipe")
    if smithing != SMITHING_COUNT:
        errors.append(f"jar smithing_transform count {smithing} != {SMITHING_COUNT}")

    # Tags: every vanilla tag the jar adds family ids to is merged exactly;
    # the mod's own scutes tag is carried.
    tag_files = [n for n in names if n.startswith("data/minecraft/tags/item/") and n.endswith(".json")]
    tagged = 0
    for name in tag_files:
        values = json.loads(archive.read(name))["values"]
        family_values = [v for v in values if v in family]
        if not family_values:
            continue
        tagged += 1
        port = port_json(name).get("values", [])
        for value in family_values:
            if value not in port:
                errors.append(f"{name}: port tag lacks {value}")
    if tagged != 13:
        errors.append(f"vanilla tags naming the family {tagged} != 13")
    scutes = port_json("data/deeperdarker/tags/item/scutes.json").get("values")
    if scutes != ["minecraft:armadillo_scute", "minecraft:turtle_scute"]:
        errors.append(f"scutes tag {scutes}")
    # The staff's two enchantment declarations, byte-equal to the jar's, and
    # the tag they name (the staff must be in it or /enchant refuses them).
    for enchantment in ("volume", "reverberation"):
        rel = f"data/deeperdarker/enchantment/{enchantment}.json"
        raw = json.loads(archive.read(rel))
        if port_json(rel) != raw:
            errors.append(f"{rel}: port file differs from the jar")
        if raw.get("supported_items") != "#deeperdarker:sonic_weapon":
            errors.append(f"{enchantment}: supported_items {raw.get('supported_items')}")
        if f"enchantment.deeperdarker.{enchantment}" not in lang:
            errors.append(f"jar lang lacks enchantment.deeperdarker.{enchantment}")
        if port_json("assets/deeperdarker/lang/en_us.json").get(
                f"enchantment.deeperdarker.{enchantment}") != lang.get(
                f"enchantment.deeperdarker.{enchantment}"):
            errors.append(f"{enchantment}: port lang differs from the jar")
    sonic_rel = "data/deeperdarker/tags/item/sonic_weapon.json"
    sonic = json.loads(archive.read(sonic_rel))
    if port_json(sonic_rel) != sonic:
        errors.append("sonic_weapon tag differs from the jar")
    if "deeperdarker:sonorous_staff" not in sonic.get("values", []):
        errors.append("sonic_weapon tag does not name the staff")
    for tag in ("incorrect_for_resonarium_tool", "incorrect_for_warden_tool"):
        raw = json.loads(archive.read(f"data/deeperdarker/tags/block/{tag}.json"))
        port = port_json(f"data/deeperdarker/tags/block/{tag}.json")
        if port != raw:
            errors.append(f"{tag}: port tag {port} != jar {raw}")

    # DDItems registration census (javap signature listing only).
    with tempfile.TemporaryDirectory(prefix="ddgear") as scratch:
        member = "com/kyanite/deeperdarker/content/DDItems.class"
        subprocess.run(["jar", "xf", str(JAR.resolve()), member],
                       cwd=scratch, check=True, capture_output=True)
        out = subprocess.run(["javap", "-p", "-classpath", scratch,
                              "com.kyanite.deeperdarker.content.DDItems"],
                             capture_output=True, text=True).stdout
    for name in ids:
        field = name.upper()
        if name.startswith("warden_"):
            expected = ARMOR["warden"]["type"] if any(
                name.endswith(f"_{piece}") for piece in ARMOR["warden"]["templates"]) \
                else "net.minecraft.world.item.Item"
        elif name.startswith("resonarium_") and any(
                name.endswith(f"_{piece}") for piece in ARMOR["resonarium"]["templates"]):
            expected = ARMOR["resonarium"]["type"]
        else:
            expected = "net.minecraft.world.item.Item"
        needle = f"DeferredItem<{expected}> {field};"
        if needle not in out:
            errors.append(f"DDItems.{field} is not DeferredItem<{expected}> (census stale)")

    if errors:
        print("verify_wardengear FAILED:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"verify_wardengear OK: {len(ids)} items declared on their templates with "
          f"upstream armor/tier numbers and equipment assets, {RECIPE_COUNT} recipes "
          f"({SMITHING_COUNT} smithing) equal to the jar transforms, 13 vanilla tags "
          f"merged, scutes carried, DDItems registrations re-measured")
    return 0


if __name__ == "__main__":
    sys.exit(main())
