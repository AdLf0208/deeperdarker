#!/usr/bin/env python3
"""Carry the warden/resonarium gear family from the jar (slice 22).

Source: the 1.4.1 jar's item models, recipes, tags and lang for the
family the coverage table records as "warden gear / smithing templates /
soul elytra / sonorous staff / ancient compass | not ported" (the two
smithing templates and sculk_transmitter were already declared by the
temple-loot union).

Declared here (24 items):
- warden armor (helmet/chestplate/leggings/boots) and tools
  (sword/axe/pickaxe/shovel/hoe);
- resonarium armor and tools, plus the `resonarium` gem and
  `resonarium_plate`;
- `reinforced_echo_shard`, `soul_elytra`, `sonorous_staff`,
  `ancient_compass`.

Numbers are derived, not guessed:
- templates are the matching vanilla gear (netherite for warden,
  diamond for resonarium, elytra, stick, compass, echo_shard,
  amethyst_shard, iron_ingot), validated against the prepared 26.3
  `items.json`; every emitted component is anchored in it (the template's
  own attribute modifiers / tool rules are edited, never invented);
- armor defense and toughness, tool attack damage and enchantability
  come from the upstream v1.4.1 `DDArmorMaterials`/`DDTiers`/`DDItems`
  constants recorded in this file (warden 4/9/7/4 def, toughness 4;
  resonarium 3/8/6/3, toughness 2; tools 2519 uses / 10 speed / +5 damage
  / 18 enchant and 1601 / 8.5 / +3 / 11);
- armor durability is vanilla's per-type base (11/16/15/13) times the
  upstream durability multiplier (40 warden, 30 resonarium), checked
  against the template's own netherite/diamond durability.
- resonarium armor carries the pin's component-removal marker for
  `minecraft:enchantable` (`ResonariumArmorItem.isEnchantable` is false);
  warden armor and every tool keep the material's enchantment value.

Recipes (25, every one carrying a family id across every recipe
subtree, measured): the 18 `minecraft:smithing_transform` gear recipes,
the two template duplication recipes, `reinforced_echo_shard`,
`resonarium_plate` (shapeless; the `deeperdarker:scutes` tag is carried),
`ancient_compass`, `sonorous_staff` and `soul_elytra`. The jar's recipe
unlock advancements are not carried, like every earlier slice's.

Tags: the 13 vanilla item tags the jar adds family ids to (axes,
chest_armor, cluster_max_harvestables, compasses, foot_armor, head_armor,
hoes, leg_armor, pickaxes, shovels, swords, enchantable/durability,
enchantable/equippable) merged as sorted unions into the port's own
additive tag files, plus `deeperdarker:scutes` (the plate recipe's
ingredient) and `deeperdarker:sonic_weapon` (the staff's own tag, which the
two carried staff enchantments name as their supported items). The jar's
own `resonarium_armor` and `dampens_vibrations` tags are read by other
families and are recorded-not-carried here.

Enchantments: `deeperdarker:volume` and `deeperdarker:reverberation`, the
staff's two definitions, carried verbatim (they carry no effects: the
staff's `releaseUsing` reads their levels in its own formulas).

Lang: every `item.deeperdarker.<id>` key of the family from the jar.

Run from the port root:  python3 tools/carry_wardengear.py [--check]
"""
import copy
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

# Upstream v1.4.1 `DDArmorMaterials` (defense per type, enchantment value,
# equip sound, repair ingredient, toughness, knockback resistance) and
# `ArmorItem.Type.getDurability(<multiplier>)` base values 11/16/15/13.
ARMOR = {
    "warden": {
        "templates": {
            "helmet": "netherite_helmet",
            "chestplate": "netherite_chestplate",
            "leggings": "netherite_leggings",
            "boots": "netherite_boots",
        },
        "points": {"helmet": 4, "chestplate": 9, "leggings": 7, "boots": 4},
        "toughness": 4.0,
        "knockback": 0.1,
        "durability_multiplier": 40,
        "template_durability_divisor": 37,  # netherite's own multiplier
        "enchantment_value": 18,
        "repair": "deeperdarker:reinforced_echo_shard",
        "asset": "deeperdarker:warden",
        "rarity": "rare",
    },
    "resonarium": {
        "templates": {
            "helmet": "diamond_helmet",
            "chestplate": "diamond_chestplate",
            "leggings": "diamond_leggings",
            "boots": "diamond_boots",
        },
        "points": {"helmet": 3, "chestplate": 8, "leggings": 6, "boots": 3},
        "toughness": 2.0,
        "knockback": 0.0,
        "durability_multiplier": 30,
        "template_durability_divisor": 33,  # diamond's own multiplier
        "enchantment_value": 10,
        "repair": "deeperdarker:resonarium",
        "asset": "deeperdarker:resonarium",
        "rarity": "common",
    },
}
ARMOR_BASE_DURABILITY = {"helmet": 11, "chestplate": 16, "leggings": 15, "boots": 13}

# Upstream `DDTiers` (durability, speed, attack-damage bonus, enchantment
# value, repair ingredient) and `DDItems`' createAttributes damage parameter.
TOOLS = {
    "warden": {
        "templates": {
            "sword": ("netherite_sword", 3.0),
            "axe": ("netherite_axe", 5.0),
            "pickaxe": ("netherite_pickaxe", 1.0),
            "shovel": ("netherite_shovel", 1.5),
            "hoe": ("netherite_hoe", -5.0),
        },
        "uses": 2519,
        "speed": 10.0,
        "damage_bonus": 5.0,
        "enchantment_value": 18,
        "repair": "deeperdarker:reinforced_echo_shard",
        "incorrect_tag": "#deeperdarker:incorrect_for_warden_tool",
        "rarity": "rare",
    },
    "resonarium": {
        "templates": {
            "sword": ("diamond_sword", 3.0),
            "axe": ("diamond_axe", 5.0),
            "pickaxe": ("diamond_pickaxe", 1.0),
            "shovel": ("diamond_shovel", 1.5),
            "hoe": ("diamond_hoe", -3.0),
        },
        "uses": 1601,
        "speed": 8.5,
        "damage_bonus": 3.0,
        "enchantment_value": 11,
        "repair": "deeperdarker:resonarium",
        "incorrect_tag": "#deeperdarker:incorrect_for_resonarium_tool",
        "rarity": "common",
    },
}

# Items that are neither armor nor tools: template, extra components.
SIMPLE = {
    "reinforced_echo_shard": {
        "template": "echo_shard",
        "rarity": "rare",
        "components": {"minecraft:damage_resistant": {"types": "#minecraft:is_fire"}},
    },
    "resonarium": {"template": "amethyst_shard", "rarity": None, "components": {}},
    "resonarium_plate": {"template": "iron_ingot", "rarity": None, "components": {}},
    "soul_elytra": {
        "template": "elytra",
        "rarity": "uncommon",
        "components": {
            "minecraft:attribute_modifiers": [
                {
                    "type": "minecraft:armor",
                    "amount": 3.0,
                    "id": "deeperdarker:armor.soul",
                    "operation": "add_value",
                    "slot": "chest",
                }
            ],
            "minecraft:max_damage": 956,
            "minecraft:repairable": {"items": "deeperdarker:soul_crystal"},
        },
    },
    "sonorous_staff": {
        "template": "stick",
        "rarity": "rare",
        # A damageable item stacks to one; the stick template stacks to 64.
        "max_stack_size": 1,
        "components": {"minecraft:max_damage": 320},
    },
    "ancient_compass": {
        "template": "compass",
        "rarity": None,
        "max_stack_size": 1,
        "components": {},
    },
}

RECIPES = [
    "ancient_compass",
    "reinforced_echo_shard",
    "resonarium_axe_smithing",
    "resonarium_boots_smithing",
    "resonarium_chestplate_smithing",
    "resonarium_helmet_smithing",
    "resonarium_hoe_smithing",
    "resonarium_leggings_smithing",
    "resonarium_pickaxe_smithing",
    "resonarium_plate",
    "resonarium_shovel_smithing",
    "resonarium_sword_smithing",
    "resonarium_upgrade_smithing_template",
    "sonorous_staff",
    "soul_elytra",
    "warden_axe_smithing",
    "warden_boots_smithing",
    "warden_chestplate_smithing",
    "warden_helmet_smithing",
    "warden_hoe_smithing",
    "warden_leggings_smithing",
    "warden_pickaxe_smithing",
    "warden_shovel_smithing",
    "warden_sword_smithing",
    "warden_upgrade_smithing_template",
]

MINECRAFT_TAGS = [
    "axes",
    "chest_armor",
    "cluster_max_harvestables",
    "compasses",
    "enchantable/durability",
    "enchantable/equippable",
    "foot_armor",
    "head_armor",
    "hoes",
    "leg_armor",
    "pickaxes",
    "shovels",
    "swords",
]


def item_ids():
    """Every item id this slice declares, in a stable order."""
    ids = []
    for material in ("warden", "resonarium"):
        ids += [f"{material}_{piece}" for piece in ARMOR[material]["templates"]]
        ids += [f"{material}_{piece}" for piece in TOOLS[material]["templates"]]
    ids += list(SIMPLE)
    return ids


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def model_and_name(name):
    return {
        "minecraft:item_model": f"deeperdarker:{name}",
        "minecraft:item_name": {"translate": f"item.deeperdarker.{name}"},
    }


def armor_declaration(material, piece, items):
    spec = ARMOR[material]
    template = spec["templates"][piece]
    name = f"{material}_{piece}"
    source = items[f"minecraft:{template}"]
    expected_base = source["minecraft:max_damage"] // spec["template_durability_divisor"]
    if expected_base != ARMOR_BASE_DURABILITY[piece]:
        raise SystemExit(
            f"{template}: durability base {expected_base} != {ARMOR_BASE_DURABILITY[piece]}"
        )
    components = model_and_name(name)
    attributes = copy.deepcopy(source["minecraft:attribute_modifiers"])
    for attribute in attributes:
        kind = attribute["type"]
        if kind == "minecraft:armor":
            attribute["amount"] = float(spec["points"][piece])
        elif kind == "minecraft:armor_toughness":
            attribute["amount"] = spec["toughness"]
        elif kind == "minecraft:knockback_resistance":
            attribute["amount"] = spec["knockback"]
    if material == "warden" and piece == "leggings":
        # `WardenArmorItem.createAttributes` on the leggings: +5 % speed.
        attributes.append(
            {
                "type": "minecraft:movement_speed",
                "amount": 0.05,
                "id": "deeperdarker:armor.warden",
                "operation": "add_value",
                "slot": "legs",
            }
        )
    components["minecraft:attribute_modifiers"] = attributes
    equippable = copy.deepcopy(source["minecraft:equippable"])
    equippable["asset_id"] = spec["asset"]
    components["minecraft:equippable"] = equippable
    components["minecraft:max_damage"] = (
        ARMOR_BASE_DURABILITY[piece] * spec["durability_multiplier"]
    )
    if material == "resonarium":
        # `ResonariumArmorItem.isEnchantable` answers false: the template's
        # default enchantable component is removed (the pin's item declaration
        # removal marker), so the enchanting table offers nothing for it.
        components["!minecraft:enchantable"] = {}
    else:
        components["minecraft:enchantable"] = {"value": spec["enchantment_value"]}
    components["minecraft:repairable"] = {"items": spec["repair"]}
    return {"template": f"minecraft:{template}", "rarity": spec["rarity"], "components": components}


def tool_declaration(material, piece, items):
    spec = TOOLS[material]
    template, parameter = spec["templates"][piece]
    name = f"{material}_{piece}"
    source = items[f"minecraft:{template}"]
    components = model_and_name(name)
    attributes = copy.deepcopy(source["minecraft:attribute_modifiers"])
    for attribute in attributes:
        if attribute["type"] == "minecraft:attack_damage":
            attribute["amount"] = spec["damage_bonus"] + parameter
    components["minecraft:attribute_modifiers"] = attributes
    components["minecraft:max_damage"] = spec["uses"]
    components["minecraft:enchantable"] = {"value": spec["enchantment_value"]}
    components["minecraft:repairable"] = {"items": spec["repair"]}
    if "minecraft:tool" in source:
        tool = copy.deepcopy(source["minecraft:tool"])
        for rule in tool["rules"]:
            if rule["blocks"].startswith("#minecraft:incorrect_for_"):
                rule["blocks"] = spec["incorrect_tag"]
            elif rule["blocks"].startswith("#minecraft:mineable/"):
                rule["speed"] = spec["speed"]
        components["minecraft:tool"] = tool
    return {"template": f"minecraft:{template}", "rarity": spec["rarity"], "components": components}


def simple_declaration(name, items):
    spec = SIMPLE[name]
    components = model_and_name(name)
    components.update(copy.deepcopy(spec["components"]))
    declaration = {"template": f"minecraft:{spec['template']}"}
    if spec.get("rarity"):
        declaration["rarity"] = spec["rarity"]
    if spec.get("max_stack_size"):
        declaration["max_stack_size"] = spec["max_stack_size"]
    declaration["components"] = components
    return declaration


def validate_against_pin(items):
    for material, spec in ARMOR.items():
        for piece, template in spec["templates"].items():
            source = items.get(f"minecraft:{template}")
            if source is None:
                raise SystemExit(f"armor template minecraft:{template} is not a pin item")
            if "minecraft:equippable" not in source or "minecraft:attribute_modifiers" not in source:
                raise SystemExit(f"minecraft:{template} lacks equippable/attribute_modifiers")
    for material, spec in TOOLS.items():
        for piece, (template, _) in spec["templates"].items():
            if f"minecraft:{template}" not in items:
                raise SystemExit(f"tool template minecraft:{template} is not a pin item")
    for name, spec in SIMPLE.items():
        if f"minecraft:{spec['template']}" not in items:
            raise SystemExit(f"item template minecraft:{spec['template']} for {name} is not a pin item")
    # Every component this carry emits is a 26.3 component: it appears on
    # at least one vanilla item in the prepared table (a patch may still
    # add one a given template lacks, e.g. max_damage on a stick).
    known = set().union(*(set(row) for row in items.values()))
    for name, spec in SIMPLE.items():
        for component in spec["components"]:
            if component not in known:
                raise SystemExit(f"{name}: component {component} is not a 26.3 item component")
    # The 26.3 smithing shape this carry emits is the prepared vanilla one:
    # plain-string ingredients and a result without a count when it is 1.
    vanilla = json.loads((RES / "data/minecraft/recipe/netherite_chestplate_smithing.json").read_text())
    if vanilla.get("type") != "minecraft:smithing_transform" or not all(
        isinstance(vanilla.get(key), str) for key in ("template", "base", "addition")
    ):
        raise SystemExit("prepared 26.3 smithing recipe shape differs from the assumed plain strings")
    if "count" in vanilla["result"]:
        raise SystemExit("prepared 26.3 smithing result carries a count")


def ingredient(value):
    if isinstance(value, str):
        return value
    if "item" in value:
        return value["item"]
    if "tag" in value:
        return "#" + value["tag"]
    raise SystemExit(f"unrecognised ingredient {value!r}")


def clean_result(result):
    out = {"id": result["id"]}
    if result.get("count", 1) != 1:
        out["count"] = result["count"]
    return out


def transform_recipe(data):
    kind = data["type"]
    if kind == "minecraft:smithing_transform":
        return {
            "type": kind,
            "template": ingredient(data["template"]),
            "base": ingredient(data["base"]),
            "addition": ingredient(data["addition"]),
            "result": clean_result(data["result"]),
        }
    out = {"type": kind}
    for key in ("category", "group", "pattern"):
        if key in data:
            out[key] = data[key]
    if "ingredients" in data:
        out["ingredients"] = [ingredient(i) for i in data["ingredients"]]
    if "key" in data:
        out["key"] = {k: ingredient(v) for k, v in data["key"].items()}
    out["result"] = clean_result(data["result"])
    order = ["type", "category", "group", "key", "ingredients", "pattern", "result"]
    return {k: out[k] for k in order if k in out}


def expected_files():
    files = {}
    archive = zipfile.ZipFile(JAR)
    items = json.loads((RES / "items.json").read_text())
    lang_jar = json.loads(archive.read("assets/deeperdarker/lang/en_us.json"))
    family = set(f"deeperdarker:{name}" for name in item_ids())

    for material in ARMOR:
        for piece in ARMOR[material]["templates"]:
            name = f"{material}_{piece}"
            files[f"data/deeperdarker/horizon/item/{name}.json"] = dump(
                armor_declaration(material, piece, items)
            )
    for material in TOOLS:
        for piece in TOOLS[material]["templates"]:
            name = f"{material}_{piece}"
            files[f"data/deeperdarker/horizon/item/{name}.json"] = dump(
                tool_declaration(material, piece, items)
            )
    for name in SIMPLE:
        files[f"data/deeperdarker/horizon/item/{name}.json"] = dump(
            simple_declaration(name, items)
        )

    for recipe in RECIPES:
        raw = json.loads(archive.read(f"data/deeperdarker/recipe/{recipe}.json"))
        files[f"data/deeperdarker/recipe/{recipe}.json"] = dump(transform_recipe(raw))

    files["data/deeperdarker/tags/item/scutes.json"] = dump(
        {"values": ["minecraft:armadillo_scute", "minecraft:turtle_scute"]}
    )
    # The staff's two enchantment definitions (no effects: releaseUsing reads
    # their levels) and the tag they name as supported items.
    for enchantment in ("volume", "reverberation"):
        raw = json.loads(archive.read(f"data/deeperdarker/enchantment/{enchantment}.json"))
        files[f"data/deeperdarker/enchantment/{enchantment}.json"] = dump(raw)
    files["data/deeperdarker/tags/item/sonic_weapon.json"] = dump(
        json.loads(archive.read("data/deeperdarker/tags/item/sonic_weapon.json"))
    )
    # The tool rules' incorrect-for tags (empty in the jar: the gear mines
    # everything correctly, the tier's own oddity, carried jar-exact).
    for tag in ("incorrect_for_resonarium_tool", "incorrect_for_warden_tool"):
        raw = json.loads(archive.read(f"data/deeperdarker/tags/block/{tag}.json"))
        files[f"data/deeperdarker/tags/block/{tag}.json"] = dump(raw)
    for tag in MINECRAFT_TAGS:
        rel = f"data/minecraft/tags/item/{tag}.json"
        existing = json.loads((ROOT / rel).read_text())["values"] if (ROOT / rel).exists() else []
        jar_values = json.loads(archive.read(f"data/minecraft/tags/item/{tag}.json"))["values"]
        for value in jar_values:
            if value.startswith("deeperdarker:") and value not in family:
                raise SystemExit(f"tag {tag} names {value}, not declared by this slice")
        files[rel] = dump({"values": sorted(set(existing) | set(jar_values))})

    lang_path = ROOT / "assets/deeperdarker/lang/en_us.json"
    lang = json.loads(lang_path.read_text())
    for name in item_ids():
        key = f"item.deeperdarker.{name}"
        if key not in lang_jar:
            raise SystemExit(f"jar lang lacks {key}")
        lang[key] = lang_jar[key]
    for enchantment in ("volume", "reverberation"):
        key = f"enchantment.deeperdarker.{enchantment}"
        if key not in lang_jar:
            raise SystemExit(f"jar lang lacks {key}")
        lang[key] = lang_jar[key]
    files["assets/deeperdarker/lang/en_us.json"] = dump({k: lang[k] for k in sorted(lang)})
    return files


def main():
    check = "--check" in sys.argv
    items = json.loads((RES / "items.json").read_text())
    validate_against_pin(items)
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
        print(f"carry_wardengear --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} wardengear files (templates validated against pin items.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
