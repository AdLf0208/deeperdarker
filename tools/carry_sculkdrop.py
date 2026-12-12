#!/usr/bin/env python3
"""Carry sculk_jaw's declaration piece (slice 16, the last blockstate).

Source: the 1.4.1 jar's blockstate/loot/lang/tags/worldgen for
`sculk_jaw` (149 jar blockstate files minus 148 declared after
slice 15, re-measured in `census-sculkdrop-0.1.15.log`).

Validated against the pin BEFORE anything is written (slices
6-15 discipline): the template must be a vanilla block in the
prepared 26.3 facts with an item and emission 0, no vanilla
template may already carry `biting`/`can_bite` (the own-property
channel is the only route), only closed-schema fields are
emitted (`template`, `item`, `state_properties`, `properties`),
and no `sounds` field at all (slice-3 crash lesson).

Per-piece verdicts (jar classes measured by javap signature
listing only, no bytecode bodies read; pin surfaces grepped by
symbol in surface.json at 11cd443):
- CARRIED (data): the declaration on the `minecraft:sculk`
  template (property-free full cube, item, emission 0 — the
  slice-12/15 sculk-family precedent) plus its two own boolean
  state properties `biting` and `can_bite` via the pin's
  `state_properties` channel. Evidence: the jar blockstate
  variants key on `biting=false/true` (cube_top models, measured
  not carried) and the jar worldgen configured feature
  `ore_sculk_jaw` names the full state set {biting=false,
  can_bite=true} — both properties are jar data, not inference.
  The transform of the silk-gated self-drop loot (single pool,
  no else pool; prepared `sculk` anchor shape), the hoe-tag
  member (last in the jar list), the lang name, and generated
  art (two cube_top models selected by `biting`; `can_bite`
  shares the model per biting value, the jar's own variant
  keying).
- BLOCKED per piece (pin symbols exist — `Registrar::
  block_entity_type` / `BlockEntitiesRegistrar::
  declare_block_entity_type`, `BlockEntityPart::
  block_entity_tick`, `hook:tick_block`, `hook:block_step_on`,
  `hook:entity_inside`, `PlayerRef::experience` /
  `give_experience_points` / `set_experience_points` — but the
  exact trigger/amount/delay semantics live in the jar's unread
  bytecode bodies, so no piece is expressible *exactly* from
  the permitted evidence; slices 10-15 precedent):
  `blocked(no-sculk-jaw-block-entity)` (the BE type + XP
  store/persistence core: `SculkJawBlockEntity.experience`,
  `stealXP(Player,int)`, `storedXP()`, load/saveAdditional) /
  `blocked(no-sculk-jaw-tick)` (scheduled `Block.tick`) /
  `blocked(no-sculk-jaw-step-on)` / `blocked(no-sculk-jaw-
  entity-inside)` / `blocked(no-sculk-jaw-xp-steal)` (the stolen
  amount and conditions are derivation-absent) /
  `blocked(no-sculk-jaw-on-remove)` / `blocked(no-sculk-jaw-
  collision-shape)` (state-dependent shape values unmeasured;
  the sculk template's cube shape rides).
- Light: the jar level lives only in registration code, so the
  block carries the template's emission (0) with no `light`
  override guessed: `blocked(no-measured-light-level)`.
- Worldgen: `ore_sculk_jaw` configured feature + placed feature
  and the three biome files naming the block ride the standing
  `blocked(dimension-otherside-code-job)` row (slices 9/12/13/
  15 precedent), not carried.

Recipe verdict (measured before carrying): the jar walk over
every `recipe/**` file in EVERY namespace found **0 recipes**
naming `sculk_jaw` — nothing to carry, nothing to craft (the
census is re-derived by `verify_sculkdrop.py`).

Loot (jar table transformed to the 26.3 shape, slices 7-15
transform discipline): a single silk-touch-gated self-drop
pool with no else pool (prepared vanilla `sculk` anchor —
byte-identical pool to the slice-15 gloomy_geyser table).

Tags (jar values measured): `minecraft:mineable/hoe` (block):
preserve-and-append merge (carry_echo/carry_remaining4
discipline so every predecessor `--check` stays green) adding
`sculk_jaw`, the jar list's last member.

Run from the port root:  python3 tools/carry_sculkdrop.py [--check]
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JAR = ROOT.parents[1] / "ports" / "_shared" / "licence-cache" / "deeperdarker-neoforge-1.21.1-1.4.1.jar"
RES = Path("/home/adlf/Desktop/horizon/.local/horizon-client/26.3")

BLOCK = "sculk_jaw"
TEMPLATE = "minecraft:sculk"
OWN_PROPS = {
    "biting": {"type": "boolean"},
    "can_bite": {"type": "boolean"},
}


def dump(obj):
    return (json.dumps(obj, indent=2) + "\n").encode()


def validate_against_pin(facts):
    gameplay = json.loads((RES / "gameplay-facts.json").read_text())
    defaults, rows = facts["defaults"], gameplay["states"]
    if TEMPLATE not in defaults:
        raise SystemExit(f"template {TEMPLATE} is not a vanilla block at the pin")
    row_item = rows[defaults[TEMPLATE]].get("item")
    if row_item in (None, "minecraft:air"):
        raise SystemExit(f"template {TEMPLATE} has no item but item=true")
    if rows[defaults[TEMPLATE]]["emission"] != 0:
        raise SystemExit(f"template {TEMPLATE} emits light (verdict stale)")
    # The sculk template must carry no properties of its own (the
    # jaw's jar-exact {biting, can_bite} set rides the own channel).
    sculk_props = facts["states"][defaults[TEMPLATE]][4].get("properties", {})
    if sculk_props:
        raise SystemExit(f"sculk template properties {sorted(sculk_props)} != [] (verdict stale)")
    # No vanilla template may already carry biting/can_bite (else
    # the own-property channel would shadow a template property).
    for name, idx in defaults.items():
        props = facts["states"][idx][4].get("properties", {}) or {}
        if "biting" in props or "can_bite" in props:
            raise SystemExit(f"vanilla template {name} already carries biting/can_bite (verdict stale)")
    # Loader verdict evidence: prepared 26.3 vanilla sculk loot
    # must ship the exact can_silk_touch string-condition shape
    # this carry emits.
    sculk_loot = (RES / "data/minecraft/loot_table/blocks/sculk.json").read_text()
    if '"condition": "minecraft:tool/can_silk_touch"' not in sculk_loot:
        raise SystemExit("prepared 26.3 loot anchor sculk lacks can_silk_touch string condition")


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
    if c.get("condition") == "minecraft:match_tool":
        ench = c.get("predicate", {}).get("predicates", {}).get("minecraft:enchantments", [])
        if any(e.get("enchantments") == "minecraft:silk_touch" for e in ench):
            return "minecraft:tool/can_silk_touch"
    raise SystemExit(f"unrecognised loot condition {c!r}")


def transform_entry(e):
    out = {}
    for k, v in e.items():
        if k == "type":
            out["type"] = v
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

    decl = {"template": TEMPLATE, "properties": {}, "item": True,
            "state_properties": OWN_PROPS}
    files[f"data/deeperdarker/horizon/block/{BLOCK}.json"] = dump(decl)

    raw = json.loads(z.read(f"data/deeperdarker/loot_table/blocks/{BLOCK}.json"))
    files[f"data/deeperdarker/loot_table/blocks/{BLOCK}.json"] = dump(transform_loot(raw))

    # Mineable hoe: preserve-and-append merge onto the shared file
    # (carry_echo/carry_remaining4 own it with the same discipline,
    # so their --checks stay green). sculk_jaw is the jar list's
    # last member.
    files["data/minecraft/tags/block/mineable/hoe.json"] = dump(
        merged_values("data/minecraft/tags/block/mineable/hoe.json", [BLOCK]))

    lang_path = ROOT / "assets/deeperdarker/lang/en_us.json"
    lang = json.loads(lang_path.read_text())
    key = f"block.deeperdarker.{BLOCK}"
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
        print(f"carry_sculkdrop --check: {len(files)} files, " + ("OK" if not bad else f"MISMATCH {bad}"))
        return 1 if bad else 0
    print(f"carried {len(files)} sculkdrop files (template validated against pin facts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
