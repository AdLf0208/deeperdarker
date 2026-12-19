#!/usr/bin/env python3
"""Independently re-measure the sculk_jaw declaration carry (slices 16, 20).

Fails (exit 1) if any census item is missing or undeclared:
- the jar blockstate keys on biting=false/true (cube_top models,
  measured not carried) and the jar worldgen ore feature names
  the full state set {biting=false, can_bite=true};
- the declaration rides `minecraft:sculk` with exactly its own
  `biting` + `can_bite` boolean state properties (no vanilla
  template carries either property, re-derived from the pin
  facts), an item, the jar's default state {biting=false,
  can_bite=true} (SculkJawBlock.registerDefaultState), the
  per-`biting` collision table (getCollisionShape: empty while
  biting, else the sculk cube), no `sounds`, no light override
  (the recorded `blocked(no-measured-light-level)` verdict);
- loot: single silk-gated self-drop pool, no else pool,
  transformed;
- recipes: 0 jar recipes name sculk_jaw across every recipe
  subtree in every namespace (re-derived);
- tags: hoe gains sculk_jaw as its last member (jar-exact
  position: the jar hoe list's final value);
- behaviour verdicts re-measured from the jar class table
  (javap signature listing; slice 20 read the v1.4.1 source
  bodies for the derivation): DDBlocks registers SCULK_JAW as
  DeferredBlock<Block>; SculkJawBlock extends BaseEntityBlock
  (BITING/CAN_BITE, stepOn, scheduled tick, entityInside,
  getCollisionShape, onRemove, newBlockEntity);
  SculkJawBlockEntity (experience, stealXP, storedXP,
  load/saveAdditional); DDBlockEntities holds the SCULK_JAW type;
- pin gate re-derived from surface.json at the campaign pin: the
  BE/XP surfaces DO exist by symbol (declare_block_entity_type,
  block_entity/block_entity_tick hooks, tick_block, block_step_on,
  entity_inside, PlayerRef XP handles) and this verifier fails if
  any cited symbol disappears; the step-on/XP-steal pieces stay
  blocked on the pin's write surface (recorded in notes.md);
- worldgen: the ore configured/placed features naming the
  block are not carried (blocked(dimension-otherside-code-job));
- remaining count: 149 jar blockstates, port declarations now
  149/149, sculk_jaw declared.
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
SURFACE = ROOT.parents[1] / "ports" / "_shared" / "sdk" / "7ec3f5b" / "surface.json"

BLOCK = "sculk_jaw"
OWN = {"biting": {"type": "boolean"}, "can_bite": {"type": "boolean"}}

# Pin symbols cited by the gate (surface.json strings). Present
# at the campaign pin; the verifier fails if the gate goes stale.
SURFACE_SYMBOLS = [
    "declare_block_entity_type",
    "hook:block_entity",
    "hook:block_entity_tick",
    "hook:tick_block",
    "hook:block_step_on",
    "hook:entity_inside",
    "handle:PlayerRef::experience",
    "give_experience_points",
    "set_experience_points",
]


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

    # Jar blockstate: variants keyed on biting only, cube_top models.
    if f"assets/deeperdarker/blockstates/{BLOCK}.json" not in names:
        errors.append(f"jar has no blockstate for {BLOCK}")
    else:
        bs = json.loads(z.read(f"assets/deeperdarker/blockstates/{BLOCK}.json"))
        if set(bs.get("variants", {})) != {"biting=false", "biting=true"}:
            errors.append(f"{BLOCK}: jar blockstate variants {sorted(bs.get('variants', {}))} != biting pair")
        models = {v.get("model") for v in bs.get("variants", {}).values()}
        if models != {"deeperdarker:block/sculk_jaw", "deeperdarker:block/sculk_jaw_biting"}:
            errors.append(f"{BLOCK}: jar models {models} (verdict stale)")

    # Jar worldgen ore feature names the full state set.
    ore = json.loads(z.read("data/deeperdarker/worldgen/configured_feature/ore_sculk_jaw.json"))
    try:
        props = ore["config"]["targets"][0]["state"]["Properties"]
        if props != {"biting": "false", "can_bite": "true"}:
            errors.append(f"ore feature state {props} != biting=false/can_bite=true (verdict stale)")
    except (KeyError, IndexError, TypeError) as e:
        errors.append(f"ore feature unparseable: {e} ({ore})")
    for rel in ("data/deeperdarker/worldgen/configured_feature/ore_sculk_jaw.json",
                "data/deeperdarker/worldgen/placed_feature/sculk_jaw.json"):
        if (ROOT / rel).exists():
            errors.append(f"port wrongly carries {rel} (worldgen rides blocked(dimension-otherside-code-job))")

    # Declaration: sculk template, own biting+can_bite booleans, the jar's
    # default state and the per-biting collision table.
    decl = port_json(f"data/deeperdarker/horizon/block/{BLOCK}.json")
    if decl.get("template") != "minecraft:sculk":
        errors.append(f"{BLOCK}: template {decl.get('template')} != minecraft:sculk")
    if decl.get("item") is not True:
        errors.append(f"{BLOCK}: item {decl.get('item')} != True")
    if set(decl.keys()) - {"template", "item", "wall_block", "properties", "state_properties",
                           "default_state", "collision_shapes"}:
        errors.append(f"{BLOCK}: declaration carries schema-unknown fields {sorted(decl)}")
    if decl.get("state_properties", {}) != OWN:
        errors.append(f"{BLOCK}: state_properties {decl.get('state_properties')} != {OWN}")
    if decl.get("default_state") != {"biting": "false", "can_bite": "true"}:
        errors.append(f"{BLOCK}: default_state {decl.get('default_state')} != the jar's "
                      "{biting=false, can_bite=true} (registerDefaultState)")
    collision = {"properties": ["biting"],
                 "values": {"false": [[0, 0, 0, 1, 1, 1]], "true": []}}
    if decl.get("collision_shapes") != collision:
        errors.append(f"{BLOCK}: collision_shapes {decl.get('collision_shapes')} != "
                      "the per-biting table (getCollisionShape)")
    if "sounds" in decl.get("properties", {}):
        errors.append(f"{BLOCK}: declaration emits a sounds field")
    if "light" in decl.get("properties", {}):
        errors.append(f"{BLOCK}: declaration carries a light override (verdict stale)")
    if "minecraft:sculk" in defaults and rows[defaults["minecraft:sculk"]]["emission"] != 0:
        errors.append("sculk template emission != 0 (light verdict stale)")
    # No vanilla template carries biting/can_bite (own channel is
    # the only route; re-derived from the prepared facts).
    for name, idx in defaults.items():
        props = facts["states"][idx][4].get("properties", {}) or {}
        if "biting" in props or "can_bite" in props:
            errors.append(f"vanilla template {name} carries biting/can_bite (own-channel verdict stale)")
            break

    # Recipe census re-derived: 0 recipes name the block anywhere.
    hits = [n for n in names if "/recipe/" in n and n.endswith(".json")
            and BLOCK in z.read(n).decode()]
    if hits:
        errors.append(f"jar recipe census for {BLOCK} is {hits}, expected [] (verdict stale)")
    if (ROOT / f"data/deeperdarker/recipe/{BLOCK}.json").exists():
        errors.append(f"port wrongly carries a recipe file for {BLOCK} (jar census is 0)")

    # Loot shape: single silk-gated self-drop pool, no else pool.
    loot = port_json(f"data/deeperdarker/loot_table/blocks/{BLOCK}.json")
    try:
        if len(loot["pools"]) != 1:
            raise ValueError(f"{len(loot['pools'])} pools")
        pool = loot["pools"][0]
        if pool.get("condition") != "minecraft:tool/can_silk_touch":
            raise ValueError(f"pool condition {pool.get('condition')}")
        if [e.get("name") for e in pool["entries"]] != [f"deeperdarker:{BLOCK}"]:
            raise ValueError(f"entries {[e.get('name') for e in pool['entries']]}")
        if pool.get("rolls") != 1:
            raise ValueError(f"rolls {pool.get('rolls')}")
    except (KeyError, IndexError, TypeError, ValueError) as e:
        errors.append(f"{BLOCK}: loot shape unparseable: {e} ({loot})")

    # Tags: jar hoe list ends with sculk_jaw; port hoe carries it last.
    jar_hoe = json.loads(z.read("data/minecraft/tags/block/mineable/hoe.json"))["values"]
    if not jar_hoe or jar_hoe[-1] != f"deeperdarker:{BLOCK}":
        errors.append(f"jar hoe list no longer ends with {BLOCK} (verdict stale): {jar_hoe[-3:] if jar_hoe else jar_hoe}")
    port_hoe = port_json("data/minecraft/tags/block/mineable/hoe.json").get("values", [])
    if f"deeperdarker:{BLOCK}" not in port_hoe:
        errors.append(f"port hoe tag missing {BLOCK}")
    elif port_hoe[-1] != f"deeperdarker:{BLOCK}":
        errors.append(f"port hoe does not end with {BLOCK} (order verdict stale)")

    # Pin gate: every cited surface symbol must still exist.
    surface_text = SURFACE.read_text() if SURFACE.exists() else ""
    for sym in SURFACE_SYMBOLS:
        if sym not in surface_text:
            errors.append(f"pin surface lost `{sym}` (gate verdict stale)")

    # Behaviour verdicts, re-measured from the jar class table
    # (javap signature listing only, no bytecode bodies read).
    with tempfile.TemporaryDirectory(prefix="ddsculkdrop") as td:
        members = ["com/kyanite/deeperdarker/content/DDBlocks.class",
                   "com/kyanite/deeperdarker/content/DDBlockEntities.class",
                   "com/kyanite/deeperdarker/content/blocks/SculkJawBlock.class",
                   "com/kyanite/deeperdarker/content/blocks/entity/SculkJawBlockEntity.class"]
        subprocess.run(["jar", "xf", str(JAR.resolve())] + members,
                       cwd=td, check=True, capture_output=True)

        def javap(cls):
            return subprocess.run(
                ["javap", "-p", "-classpath", td, cls],
                capture_output=True, text=True).stdout

        out = javap("com.kyanite.deeperdarker.content.DDBlocks")
        if "DeferredBlock<net.minecraft.world.level.block.Block> SCULK_JAW;" not in out:
            errors.append("DDBlocks lost plain SCULK_JAW registration (verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.DDBlockEntities")
        if "SCULK_JAW" not in out:
            errors.append("DDBlockEntities lost SCULK_JAW holder (verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.SculkJawBlock")
        if "extends net.minecraft.world.level.block.BaseEntityBlock" not in out:
            errors.append("SculkJawBlock does not extend BaseEntityBlock (verdict stale)")
        for needle in ("BooleanProperty BITING;", "BooleanProperty CAN_BITE;",
                       "stepOn", "void tick", "entityInside", "getCollisionShape",
                       "createBlockStateDefinition", "onRemove", "newBlockEntity"):
            if needle not in out:
                errors.append(f"SculkJawBlock lost {needle} (behaviour verdict stale)")
        out = javap("com.kyanite.deeperdarker.content.blocks.entity.SculkJawBlockEntity")
        for needle in ("int experience;", "stealXP", "storedXP", "loadAdditional", "saveAdditional"):
            if needle not in out:
                errors.append(f"SculkJawBlockEntity lost {needle} (behaviour verdict stale)")

    # Remaining count: 149 jar blockstates; declarations now 149.
    jar_bs = sorted(Path(n).stem for n in names
                    if n.startswith("assets/deeperdarker/blockstates/") and n.endswith(".json"))
    declared = sorted(p.stem for p in (ROOT / "data/deeperdarker/horizon/block").glob("*.json"))
    if len(jar_bs) != 149:
        errors.append(f"jar blockstate count {len(jar_bs)} != 149 (verdict stale)")
    if len(declared) != 149:
        errors.append(f"port declared count {len(declared)} != 149 (148 prior + sculk_jaw)")
    if BLOCK not in declared:
        errors.append("sculk_jaw undeclared (declaration piece not carried)")

    if errors:
        print("verify_sculkdrop FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("verify_sculkdrop OK: sculk_jaw declared (sculk template; own biting+can_bite booleans; "
          "default_state {biting=false, can_bite=true}; per-biting collision table), "
          "jar ore feature state {biting=false, can_bite=true} re-derived, 0 jar recipes re-derived, "
          "silk-gated self-drop loot transformed, hoe gains sculk_jaw last, "
          "SculkJawBlock/SculkJawBlockEntity/DDBlockEntities signatures re-measured, "
          "pin BE/XP/tick/step/entity surfaces cited present, "
          "worldgen features not carried, declared 149/149")
    return 0


if __name__ == "__main__":
    sys.exit(main())
