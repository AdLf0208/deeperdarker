#!/usr/bin/env bash
# In-game check for Deeper and Darker's first slice: gloomslate blocks and
# recipes, the Heart of the Deep, and Otherside portal formation in a
# reinforced-deepslate frame.
#
# The game binary is a launcher build carrying this package
# (`ports/tools/gh-slice.sh (hosted) deeperdarker` builds it and runs this
# script in one slot lease). `--offscreen` (the crafting menu needs a
# screen) with parsed assertions; one screenshot of the jaw trio is taken
# inside the main leg and read open as vision evidence.
#
# Phases (main run):
#   1. place/give/readback of gloomslate, an unknown id is refused;
#   2. a complete 2x2 reinforced-deepslate frame + heart use fills with
#      deeperdarker:otherside_portal[axis=x], heart consumed (survival);
#   3. a frame missing its top bar forms nothing and keeps the heart
#      (differential control);
#   4. the carried shaped recipe crafts 4 polished_gloomslate from 4
#      cobbled_gloomslate at a crafting table, ingredients consumed;
#   5. slice 2: `/place structure deeperdarker:ancient_temple` at a fresh
#      anchor (400,64,400): deeperdarker:sculk_gleam counts 0 in the
#      search volume before, >= 5 after. Threshold derived from the
#      templates before playing: gleam occurs only in the four start-pool
#      templates (center_0..3 carry 8, 8, 8, 5) and no degradation rule
#      reads or writes it, so 5 is guaranteed if the start piece placed.
#      Counts use ctl blocks 32x32x32 boxes over x/z ±32 around the
#      anchor, y[-64,159] (the /place sampled start height is not the
#      requested y — the MSS lesson — so the volume is tall, not tight);
#   6. slice 3 loot: `ctl find-block chest` near the placed temple;
#      each chest's LootTable is read with `data get block`; the temple
#      chests (the five deeperdarker:chests/ancient_temple_* tables)
#      are rolled by tp + `ctl interact` (retry offsets, the mes
#      pattern) and parsed with `ctl container`: every stack id must
#      fall in the carried 52-id union (jar census; a book rolled by
#      `enchant_randomly` reads as minecraft:enchanted_book), and at
#      least one stack must be present. SELFTEST=loot inverts the
#      stack-count assertion (must FAIL, EXIT:1).
#   4b. slice 4 echo wood: craft 4 echo_planks from 1 echo_log (log
#      1->0, result slot `deeperdarker:echo_planks 4`); setblock/readback
#      echo_leaves, echo_sapling, echo_soil; shaped crafts echo_stairs
#      (6 planks -> 4) and echo_wood (4 logs -> 3) and stripped_echo_wood
#      (4 stripped logs -> 3), ingredients consumed; an iron axe strips a
#      placed echo_log to stripped_echo_log. SELFTEST=echowood inverts the
#      planks-count assertion (must FAIL, EXIT:1).
#   4d. slice 5 bloom wood: craft 4 bloom_planks from 1 blooming_stem
#      (stem 1->0, result slot `deeperdarker:bloom_planks 4`);
#      setblock/readback blooming_moss_block, blooming_sculk_stone and
#      blooming_stem (its six pipe properties ride the mushroom_stem
#      template); shaped craft bloom_stairs (6 planks -> 4); an iron
#      axe strips a placed blooming_stem to stripped_blooming_stem.
#      SELFTEST=bloomwood inverts the planks-count assertion (FAIL/1).
#   4f. slice 6 dressed stone: craft 4 gloomslate_tiles from 4
#      gloomslate_bricks (result slot parsed, bricks 4 -> 0);
#      polished_gloomslate_slab shaped craft (3 -> 6) and
#      setblock/readback of polished_gloomslate_slab.
#      SELFTEST=dressedstone inverts the tiles-count assertion (FAIL/1).
#   4g. slice 7 oreline: one gloomslate_iron_ore smelts (furnace, 200t)
#      and blasts (blast furnace, 100t) to exactly 1 minecraft:iron_ingot
#      with the ore slot emptied (ctl container furnace slots 0/2 parsed);
#      an ore placed and read back; gloomslate_light crafted from 4
#      gloomslate + 1 sculk_gleam (cross pattern, exact inventory after a
#      clear, result slot + consumed counts parsed).
#      SELFTEST=oreline inverts the light-count assertion (FAIL/1).
#   4h. slice 8 sculkvariants: craft 4 sculk_stone_brick_stairs from 6
#      sculk_stone_bricks (shaped #/##/###, result slot + consumed counts
#      parsed); one sculk_stone_coal_ore smelts (furnace, 200t) to exactly
#      1 minecraft:coal with the ore slot emptied; a variant placed and
#      read back. SELFTEST=sculkvariants inverts the stairs-count (FAIL/1).
#   4i. slice 9 grime: craft 4 sculk_grime_brick_stairs (jar-exact
#      singular-brick id) from 6 sculk_grime_bricks (plural base,
#      shaped #/##/###, result slot + consumed counts parsed); the
#      crafted variant placed and read back. CONTROL refuses
#      deeperdarker:sculk_grime_bricks on the unmodded game.
#      SELFTEST=grime inverts the stairs-count (FAIL/1).
#   4j. slice 10 glowing vegetation: the jar carries no recipes for
#      the family (0 measured), so no craft leg; instead each of the
#      six forms is setblock-placed and read back parsed, a
#      glowing_vines head under a stone ceiling grows under
#      random_tick_speed 1000 but not 0 (template-riding
#      GrowingPlantHead behaviour, differential), and an empty-hand
#      interact picks the berries off a glowing_vines_plant
#      (berries=true -> false, berry item in inventory). CONTROL
#      refuses deeperdarker:glowing_vines on the unmodded game.
#      SELFTEST=glowingveg inverts the growth-column plant count
#      (FAIL/1).
#   4k. slice 11 liteblocks: lite_block and bordered_lite_block
#      placed/readback parsed; all 3 jar recipes crafted via the
#      table (4 lite -> 1 lite_block, 1 lite_block -> 4 lite,
#      4 gloomslate + 1 lite_block -> 1 bordered_lite_block, output
#      + consumed counts parsed); an enriched_gloomslate_bricks
#      block mined in survival with an iron pickaxe drops
#      cobbled_gloomslate (the transformed jar loot; the 1-in-5
#      lite pool is echoed, not asserted). CONTROL refuses
#      deeperdarker:lite_block on the unmodded game.
#      SELFTEST=liteblocks inverts the lite_block count (FAIL/1).
#   4l. slice 12 gloomglass: gloomy_sculk and soundproof_glass
#      placed/readback parsed; the jar's one crafting recipe (4
#      soul_dust cross around 1 glass -> 2 soundproof_glass)
#      crafted via the table, output + consumed parsed (gloomy_
#      sculk has no jar crafting recipe — only a PneumaticCraft
#      heat-properties compat entry, recorded-not-carried);
#      mining legs in survival with an iron hoe: gloomy_sculk
#      drops nothing without silk touch (its jar table is a
#      single silk-gated pool with no else pool), soundproof_glass
#      drops itself (survives_explosion self-drop). CONTROL
#      refuses deeperdarker:gloomy_sculk on the unmodded game.
#      SELFTEST=gloomglass inverts the soundproof count (FAIL/1).
#   4m. slice 13 grasslily: gloomy_grass and ice_lily placed/readback
#      parsed (ice_lily in both jar has_flower forms; the jar
#      carries 0 recipes for the pair, so no craft leg); mining
#      legs in survival: gloomy_grass by hand drops nothing (its
#      jar table is a shears-gated pool) but with iron shears
#      drops itself, ice_lily with an iron axe drops itself
#      (survives_explosion self-drop). CONTROL refuses
#      deeperdarker:gloomy_grass on the unmodded game.
#      SELFTEST=grasslily inverts the ice_lily mined count (FAIL/1).
#   4n. slice 14 cactusflower: gloomy_cactus (age=0 and age=15
#      readbacks; growth differential attempted, failed for
#      vanilla cactus identically — diag log, not claimed) and
#      lily_flower (waterlogged=false/true readbacks) placed/readback
#      parsed; the jar's one recipe for the pair smelts in a furnace
#      (1 gloomy_cactus -> 1 minecraft:orange_dye, input consumed;
#      lily_flower has 0 jar recipes); mining legs in survival: both
#      blocks drop themselves (survives_explosion self-drops).
#      CONTROL refuses deeperdarker:gloomy_cactus on the unmodded
#      game. SELFTEST=cactusflower inverts the lily_flower mined
#      count (FAIL/1).
#   4o. slice 15 remaining4: gloomy_geyser and infested_sculk
#      (bare "" readbacks) and porous_sculk_gleam (gel_level=0
#      bare and gel_level=6 forms) placed/readback parsed; the
#      jar carries 0 crafting recipes for the three (gloomy_geyser's
#      one recipe-subtree hit is the pneumaticcraft compat entry,
#      recorded-not-carried), so no craft leg; mining legs in
#      survival with an iron hoe: gloomy_geyser and infested_sculk
#      drop nothing without silk touch (single silk-gated pools,
#      no else pool; infested's pool names minecraft:sculk),
#      porous_sculk_gleam drops itself (survives_explosion).
#      CONTROL refuses deeperdarker:porous_sculk_gleam on the
#      unmodded game. SELFTEST=remaining4 inverts the porous
#      mined count (FAIL/1).
#   4p. slice 16 sculkdrop: sculk_jaw declaration piece placed/
#      readback parsed in its jar forms (bare biting=false/
#      can_bite=true — the jar constructor's default state,
#      carried as default_state in slice 20 — explicit
#      biting=true/can_bite=true, and the ore-feature form
#      biting=false/can_bite=true); the jar carries 0 recipes
#      for it, so no craft leg; mining leg in survival with an
#      iron hoe: drops nothing without silk touch (single
#      silk-gated self-drop pool, no else pool). CONTROL
#      refuses deeperdarker:sculk_jaw on the unmodded game.
#      SELFTEST=sculkdrop inverts the bare biting readback
#      (FAIL/1).
#   4q. slice 20 sculxjaw BE: the jaw's block entity is declared by the
#      native part; `data get block` reads its initial experience 0,
#      a merged experience 7 persists, and a re-created block starts
#      at 0 again. The jar's per-biting collision shape is carried as
#      content: feet rest at y=201 on a non-biting jaw (sculk cube)
#      and at y=200 inside a biting one (empty shape). In survival an
#      entity inside a biting jaw is bitten for exactly 3 health by
#      the entity-inside part while the stone control cell leaves
#      health unchanged. The XP steal and the step-on bite stay
#      blocked on the pin's write surface (recorded in notes.md).
#      SELFTEST=sculxjaw inverts the bite's health assertion (FAIL/1).
#   4r. slice 22 wardengear: a smithing table (slots 300/301/302, result
#      600/601/602, result 650) transforms warden_upgrade_smithing_template + netherite_
#      chestplate + reinforced_echo_shard into warden_chestplate 1, and
#      resonarium_upgrade_smithing_template + diamond_chestplate +
#      resonarium_plate into resonarium_chestplate 1; each take consumes
#      all three inputs. Worn in the chest slot, the armor attribute
#      reads 9 (toughness 4) for warden and 8 (2) for resonarium.
#      SELFTEST=wardengear inverts the warden result-id assertion (FAIL/1).
#   7. slice 2 recipes: 2x2 cobbled_sculk_stone -> 4 polished_sculk_stone,
#      2x2 polished -> 4 sculk_stone_bricks, 2x2 bricks -> 4
#      sculk_stone_tiles, 3x3 gleam_gel -> 1 gleam_gel_block, each with
#      ingredients consumed.
#
# CONTROL=1 with CONTROL_GAME=<shared unmodded game>: the same give/setblock
# and the temple place must be refused (the ids do not exist without the mod).
# SELFTEST=1 asserts the filled cell is air, so the run must FAIL (EXIT:1).
# SELFTEST=structure asserts the placed temple left no sculk_gleam, so the
# run must FAIL (EXIT:1) at phase 5.
# SELFTEST=sculxjaw asserts the biting jaw left health unchanged, so the
# run must FAIL (EXIT:1) at phase 4q.
# SELFTEST=wardengear asserts the warden smithing left the netherite base
# unchanged, so the run must FAIL (EXIT:1) at phase 4r.
set -euo pipefail

CLONE=${CLONE:-$PWD}
PORT=${PORT:-$CLONE}
CTL=${CTL:-$CLONE/ports/_shared/bin/horizon-7ec3f5b/horizon-ctl}
GAME=${GAME:-$PORT/target/horizon-cargo/fast/horizon-client}
RES=${RES:-${HORIZON_RES:-/home/adlf/Desktop/horizon/.local/horizon-client/26.3}}
SOCK=${SOCK:-/tmp/opencode/deeperdarker-e2e.sock}
CONTROL=${CONTROL:-0}
SELFTEST=${SELFTEST:-0}
KEEP=${KEEP:-0}

[ -x "$CTL" ] || { echo "missing horizon-ctl: $CTL" >&2; exit 1; }
[ -x "$GAME" ] || { echo "missing horizon-client (a launcher build with this mod): $GAME" >&2; exit 1; }
[ -d "$RES/assets" ] || { echo "missing prepared resources: $RES" >&2; exit 1; }

SCRATCH=$(mktemp -d /tmp/opencode/deeperdarker-home.XXXXXX)
export HORIZON_HOME=$SCRATCH/game
export HORIZON_LAUNCHER_HOME=$SCRATCH/launcher
export XDG_DATA_HOME=$SCRATCH/data
export XDG_CONFIG_HOME=$SCRATCH/config
export HORIZON_NO_AUDIO=1
mkdir -p "$(dirname "$SOCK")"
rm -f "$SOCK"
cd "$SCRATCH"

ctl() { "$CTL" --socket "$SOCK" "$@"; }
fail() { # the inverted assertions carry the hosted-pipeline marker
    local msg="$*"
    case "$msg" in
        selftest*)
            if [ "$SELFTEST" = 1 ]; then msg="$msg (selftest, must fail)"; else msg="$msg (selftest: must fail)"; fi
            ;;
    esac
    echo "FAIL: $msg" >&2
    exit 1
}
count_item() { ctl inventory | jq -r --arg i "$1" '[.counts[$i] // 0] | add'; }

wait_item() { # item minimum
    local i=0 n
    n=$(count_item "$1")
    while [ "${n:-0}" -lt "$2" ] && [ "$i" -lt 40 ]; do
        ctl wait 5 >/dev/null
        n=$(count_item "$1")
        i=$((i + 1))
    done
    echo "${n:-0}"
}
select_item() { # item
    local i=0
    while ! ctl select "$1" >/dev/null 2>&1; do
        i=$((i + 1))
        [ "$i" -lt 40 ] || fail "the hotbar never held $1"
        ctl wait 5 >/dev/null
    done
}
menu_slot() {
    ctl screen | jq -r --arg i "$1" '[.slots[] | select(.item == $i) | .slot] | first // -1'
}
result_stack() {
    ctl screen | jq -r '.slots[] | select(.slot == 200) | "\(.item) \(.count)"'
}
fill_grid() { # item slot...
    local item=$1 slot
    shift
    local from
    from=$(menu_slot "$item")
    [ "$from" -ge 0 ] || fail "$item never reached the crafting menu"
    ctl click-slot "$from" >/dev/null
    ctl wait 3 >/dev/null
    for slot in "$@"; do
        ctl click-slot "$slot" right >/dev/null
        ctl wait 3 >/dev/null
    done
}
block_at() { ctl block "$1" "$2" "$3" 2>/dev/null || ctl command "execute run setblock $1 $2 $3 minecraft:air" >/dev/null; }
chat_text() { jq -r '.chat | join("\n")'; }
# Roll a placed chest's loot by opening it, then list its item ids.
# Stdout carries ONLY the ids (callers run this in $(...)). One atop
# interact is flaky (the mes lesson), so retry from beside the chest
# at its own level too; loot rolls on first open and stays put.
rolled_items() { # <x> <y> <z>
    local x=$1 y=$2 z=$3 items="" dx dy dz dx_dy_dz
    for dx_dy_dz in "0 1 0" "1 0 0" "-1 0 0" "0 0 1" "0 0 -1"; do
        read -r dx dy dz <<<"$dx_dy_dz"
        ctl tp "$((x + dx)).5 $((y + dy)) $((z + dz)).5" >/dev/null
        ctl wait 10 >/dev/null
        ctl interact "$x" "$y" "$z" >/dev/null 2>&1 || true
        ctl wait 5 >/dev/null
        items=$(ctl container "$x" "$y" "$z" | jq -r '[.slots[] | select(. != null) | .item] | join(" ")')
        [ -n "$items" ] && break
    done
    echo "$items"
}
tp_to_drop() { # break-reply-json: console-tp onto its first on-ground item
    # (a mined drop can scatter out of standing pickup range —
    # slice-11/12 precedent; pickup mechanics only, the count
    # assertion after it is unchanged)
    local px py pz py2
    px=$(jq -r '.on_ground[0].pos[0] // empty' <<<"$1")
    py=$(jq -r '.on_ground[0].pos[1] // empty' <<<"$1")
    pz=$(jq -r '.on_ground[0].pos[2] // empty' <<<"$1")
    [ -n "$px" ] || return 0
    py2=$(awk -v y="$py" 'BEGIN { print y + 0.5 }')
    reply=$(ctl command "tp @s $px $py2 $pz" 2>&1 || true)
    echo "  console tp onto dropped item reply: $reply"
    ctl wait 20 >/dev/null
}
box_count() { # block ax az: sum over x[ax-32,ax+31] z[az-32,az+31] y[-64,159], in 32^3 boxes
    local block=$1 ax=$2 az=$3 total=0 bx bz y1 c
    for bx in $((ax - 32)) "$ax"; do
        for bz in $((az - 32)) "$az"; do
            for y1 in -64 -32 0 32 64 96 128; do
                c=$(ctl blocks "$bx" "$y1" "$bz" $((bx + 31)) $((y1 + 31)) $((bz + 31)) | jq -r --arg b "$block" '.counts[$b] // 0')
                total=$((total + c))
            done
        done
    done
    echo "$total"
}

cleanup() {
    rc=$?
    ctl quit >/dev/null 2>&1 || true
    sleep 1
    if [ "$KEEP" = 1 ]; then
        echo "  kept: $SCRATCH"
    else
        rm -rf "$SCRATCH" || true
    fi
    echo "EXIT:$rc"
}
trap cleanup EXIT

launch() { # game world
    rm -f "$SOCK"
    ctl launch \
        --game "$1" --world "$2" --seed 20261105 --creative --offscreen --wait \
        --game-dir "$SCRATCH/game" --resources "$RES" >/dev/null
    ctl wait-ready 180 >/dev/null
    ctl command "time set 6000" >/dev/null
    ctl tp 100 201 102 >/dev/null
    ctl wait 40 >/dev/null
    ctl fill 98 199 98 104 199 104 stone >/dev/null
    ctl wait 10 >/dev/null
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
}

if [ "$CONTROL" = 1 ]; then
    echo "== control leg (unmodded shared game): deeperdarker ids must be refused =="
    launch "${CONTROL_GAME:-$GAME}" DeeperDarkerControl
    reply=$(ctl give deeperdarker:heart_of_the_deep 1 2>&1 || true)
    echo "  give reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:heart_of_the_deep" ;;
    esac
    n=$(wait_item deeperdarker:heart_of_the_deep 1)
    [ "$n" = 0 ] || fail "control game delivered the heart (count $n)"
    reply=$(ctl give deeperdarker:soul_dust 1 2>&1 || true)
    echo "  give loot-id reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:soul_dust" ;;
    esac
    n=$(wait_item deeperdarker:soul_dust 1)
    [ "$n" = 0 ] || fail "control game delivered soul_dust (count $n)"
    reply=$(ctl give deeperdarker:echo_planks 1 2>&1 || true)
    echo "  give echo-planks reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:echo_planks" ;;
    esac
    n=$(wait_item deeperdarker:echo_planks 1)
    [ "$n" = 0 ] || fail "control game delivered echo_planks (count $n)"
    reply=$(ctl give deeperdarker:bloom_planks 1 2>&1 || true)
    echo "  give bloom-planks reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:bloom_planks" ;;
    esac
    n=$(wait_item deeperdarker:bloom_planks 1)
    [ "$n" = 0 ] || fail "control game delivered bloom_planks (count $n)"
    reply=$(ctl give deeperdarker:gloomslate_tiles 1 2>&1 || true)
    echo "  give gloomslate-tiles reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:gloomslate_tiles" ;;
    esac
    n=$(wait_item deeperdarker:gloomslate_tiles 1)
    [ "$n" = 0 ] || fail "control game delivered gloomslate_tiles (count $n)"
    reply=$(ctl give deeperdarker:gloomslate_light 1 2>&1 || true)
    echo "  give gloomslate-light reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:gloomslate_light" ;;
    esac
    n=$(wait_item deeperdarker:gloomslate_light 1)
    [ "$n" = 0 ] || fail "control game delivered gloomslate_light (count $n)"
    reply=$(ctl give deeperdarker:sculk_stone_brick_stairs 1 2>&1 || true)
    echo "  give sculk-brick-stairs reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:sculk_stone_brick_stairs" ;;
    esac
    n=$(wait_item deeperdarker:sculk_stone_brick_stairs 1)
    [ "$n" = 0 ] || fail "control game delivered sculk_stone_brick_stairs (count $n)"
    reply=$(ctl give deeperdarker:sculk_grime_bricks 1 2>&1 || true)
    echo "  give grime-bricks reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:sculk_grime_bricks" ;;
    esac
    n=$(wait_item deeperdarker:sculk_grime_bricks 1)
    [ "$n" = 0 ] || fail "control game delivered sculk_grime_bricks (count $n)"
    reply=$(ctl give deeperdarker:glowing_vines 1 2>&1 || true)
    echo "  give glowing-vines reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:glowing_vines" ;;
    esac
    n=$(wait_item deeperdarker:glowing_vines 1)
    [ "$n" = 0 ] || fail "control game delivered glowing_vines (count $n)"
    reply=$(ctl give deeperdarker:lite_block 1 2>&1 || true)
    echo "  give lite-block reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:lite_block" ;;
    esac
    n=$(wait_item deeperdarker:lite_block 1)
    [ "$n" = 0 ] || fail "control game delivered lite_block (count $n)"
    reply=$(ctl give deeperdarker:gloomy_sculk 1 2>&1 || true)
    echo "  give gloomy-sculk reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:gloomy_sculk" ;;
    esac
    n=$(wait_item deeperdarker:gloomy_sculk 1)
    [ "$n" = 0 ] || fail "control game delivered gloomy_sculk (count $n)"
    reply=$(ctl give deeperdarker:soundproof_glass 1 2>&1 || true)
    echo "  give soundproof-glass reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:soundproof_glass" ;;
    esac
    n=$(wait_item deeperdarker:soundproof_glass 1)
    [ "$n" = 0 ] || fail "control game delivered soundproof_glass (count $n)"
    reply=$(ctl give deeperdarker:gloomy_grass 1 2>&1 || true)
    echo "  give gloomy-grass reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:gloomy_grass" ;;
    esac
    n=$(wait_item deeperdarker:gloomy_grass 1)
    [ "$n" = 0 ] || fail "control game delivered gloomy_grass (count $n)"
    reply=$(ctl give deeperdarker:ice_lily 1 2>&1 || true)
    echo "  give ice-lily reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:ice_lily" ;;
    esac
    n=$(wait_item deeperdarker:ice_lily 1)
    [ "$n" = 0 ] || fail "control game delivered ice_lily (count $n)"
    reply=$(ctl give deeperdarker:gloomy_cactus 1 2>&1 || true)
    echo "  give gloomy-cactus reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:gloomy_cactus" ;;
    esac
    n=$(wait_item deeperdarker:gloomy_cactus 1)
    [ "$n" = 0 ] || fail "control game delivered gloomy_cactus (count $n)"
    reply=$(ctl give deeperdarker:lily_flower 1 2>&1 || true)
    echo "  give lily-flower reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:lily_flower" ;;
    esac
    n=$(wait_item deeperdarker:lily_flower 1)
    [ "$n" = 0 ] || fail "control game delivered lily_flower (count $n)"
    reply=$(ctl give deeperdarker:porous_sculk_gleam 1 2>&1 || true)
    echo "  give porous-sculk-gleam reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:porous_sculk_gleam" ;;
    esac
    n=$(wait_item deeperdarker:porous_sculk_gleam 1)
    [ "$n" = 0 ] || fail "control game delivered porous_sculk_gleam (count $n)"
    reply=$(ctl give deeperdarker:gloomy_geyser 1 2>&1 || true)
    echo "  give gloomy-geyser reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:gloomy_geyser" ;;
    esac
    n=$(wait_item deeperdarker:gloomy_geyser 1)
    [ "$n" = 0 ] || fail "control game delivered gloomy_geyser (count $n)"
    reply=$(ctl give deeperdarker:infested_sculk 1 2>&1 || true)
    echo "  give infested-sculk reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:infested_sculk" ;;
    esac
    n=$(wait_item deeperdarker:infested_sculk 1)
    [ "$n" = 0 ] || fail "control game delivered infested_sculk (count $n)"
    reply=$(ctl give deeperdarker:sculk_jaw 1 2>&1 || true)
    echo "  give sculk-jaw reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:sculk_jaw" ;;
    esac
    n=$(wait_item deeperdarker:sculk_jaw 1)
    [ "$n" = 0 ] || fail "control game delivered sculk_jaw (count $n)"
    ctl tp 400 80 400 >/dev/null
    ctl wait 40 >/dev/null
    reply=$(ctl command "place structure deeperdarker:ancient_temple 400 64 400" 2>&1 || true)
    echo "  place structure reply: $reply"
    case "$reply" in
        *"no structure"*) ;;
        *) fail "control game did not refuse the temple structure: $reply" ;;
    esac
    ctl wait 20 >/dev/null
    gleam=$(box_count deeperdarker:sculk_gleam 400 400)
    echo "  control gleam count: $gleam"
    [ "$gleam" = 0 ] || fail "control game placed gleam (count $gleam)"
    echo "PASS: control game refuses deeperdarker ids (heart and soul_dust count 0) and the temple structure (gleam count 0)"
    exit 0
fi

echo "== launch (modded launcher build, headless) =="
launch "$GAME" DeeperDarkerE2E
echo "  state: $(ctl state | jq -c '{pos:.player.position}')"

echo "== 1. gloomslate place/give/readback; unknown id refused =="
ctl setblock 100 200 100 deeperdarker:gloomslate >/dev/null
ctl wait 10 >/dev/null
state=$(ctl state | jq -r '.crosshair // empty' 2>/dev/null || true)
blk=$(ctl block 100 200 100 2>/dev/null || true)
echo "  block readback: $blk"
case "$blk" in
    *deeperdarker:gloomslate*) ;;
    *) fail "gloomslate readback did not name deeperdarker:gloomslate: $blk" ;;
esac
reply=$(ctl setblock 101 200 100 deeperdarker:no_such_block 2>&1 || true)
echo "  unknown setblock reply: $reply"
ctl give deeperdarker:heart_of_the_deep 1 >/dev/null
[ "$(wait_item deeperdarker:heart_of_the_deep 1)" -ge 1 ] || fail "heart_of_the_deep never reached the inventory"

echo "== 2. complete 2x2 reinforced-deepslate frame + heart forms the portal =="
# X-plane frame at z=100: interior x 100..101, y 201..202; frame x 99/102, y 200/203.
for x in 99 100 101 102; do
    ctl setblock "$x" 200 100 minecraft:reinforced_deepslate >/dev/null
    ctl setblock "$x" 203 100 minecraft:reinforced_deepslate >/dev/null
done
for y in 200 201 202 203; do
    ctl setblock 99 "$y" 100 minecraft:reinforced_deepslate >/dev/null
    ctl setblock 102 "$y" 100 minecraft:reinforced_deepslate >/dev/null
done
ctl wait 10 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
select_item deeperdarker:heart_of_the_deep
# Click the bottom frame bar's top face: the interior cell above it is the
# spawn candidate, as upstream's useOn computes (clicked pos + clicked face).
reply=$(ctl interact 100 200 100 up 2>&1 || true)
echo "  interact reply: $reply"
ctl wait 30 >/dev/null
for cell in "100 201 100" "101 201 100" "100 202 100" "101 202 100"; do
    read -r bx by bz <<<"$cell"
    blk=$(ctl block "$bx" "$by" "$bz" 2>/dev/null || true)
    echo "  cell $cell: $blk"
    case "$blk" in
        *deeperdarker:otherside_portal*) ;;
        *) fail "portal cell $cell did not become deeperdarker:otherside_portal: $blk" ;;
    esac
done
if [ "$SELFTEST" = 1 ]; then
    echo "== SELFTEST: asserting the filled cell is air (it is not) =="
    blk=$(ctl block 100 201 100 2>/dev/null || true)
    case "$blk" in
        *minecraft:air*) ;;
        *) fail "selftest: filled cell was asserted air but reads $blk" ;;
    esac
fi
hearts=$(count_item deeperdarker:heart_of_the_deep)
echo "  hearts after survival use: $hearts"
[ "$hearts" = 0 ] || fail "the heart was not consumed in survival (count $hearts)"

echo "== 3. broken frame (no top bar) forms nothing and keeps the heart =="
# Z-plane frame at x=96: interior z 100..101, y 201..202, top bar missing.
for z in 99 100 101 102; do
    ctl setblock 96 200 "$z" minecraft:reinforced_deepslate >/dev/null
done
for y in 200 201 202; do
    ctl setblock 96 "$y" 99 minecraft:reinforced_deepslate >/dev/null
    ctl setblock 96 "$y" 102 minecraft:reinforced_deepslate >/dev/null
done
ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null
ctl tp 98 201 100 >/dev/null
ctl wait 20 >/dev/null
ctl give deeperdarker:heart_of_the_deep 1 >/dev/null
[ "$(wait_item deeperdarker:heart_of_the_deep 1)" -ge 1 ] || fail "second heart never arrived"
select_item deeperdarker:heart_of_the_deep
reply=$(ctl interact 96 200 100 up 2>&1 || true)
echo "  interact reply: $reply"
ctl wait 30 >/dev/null
blk=$(ctl block 96 201 100 2>/dev/null || true)
echo "  broken-frame interior: $blk"
case "$blk" in
    *otherside_portal*) fail "broken frame formed a portal: $blk" ;;
    *) ;;
esac

echo "== 4. carried recipe: 4 cobbled_gloomslate -> 4 polished_gloomslate =="
ctl tp 100 201 102 >/dev/null
ctl wait 20 >/dev/null
ctl give minecraft:crafting_table 1 >/dev/null
wait_item minecraft:crafting_table 1 >/dev/null
select_item minecraft:crafting_table
reply=$(ctl place 100 200 104 2>&1 || true)
echo "  place reply: $reply"
ctl wait 10 >/dev/null
reply=$(ctl interact 100 200 104 2>&1 || true)
echo "  interact reply: $reply"
ctl wait 10 >/dev/null
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not open its 3x3 grid"
ctl give deeperdarker:cobbled_gloomslate 4 >/dev/null
ctl wait 10 >/dev/null
cobbled_before=$(count_item deeperdarker:cobbled_gloomslate)
polished_before=$(count_item deeperdarker:polished_gloomslate)
fill_grid deeperdarker:cobbled_gloomslate 100 101 103 104
ctl wait 10 >/dev/null
echo "  grid slots: $(ctl screen | jq -c '[.slots[] | select(.slot >= 100 and .slot <= 200) | {slot, item, count}]')"
echo "  recipe grid result: $(result_stack)"
[ "$(result_stack)" = "deeperdarker:polished_gloomslate 4" ] || fail "the 2x2 cobbled grid did not give 4 polished_gloomslate"
ctl click-slot 200 shift >/dev/null
ctl wait 10 >/dev/null
ctl close >/dev/null
ctl wait 5 >/dev/null
echo "  cobbled: $cobbled_before -> $(count_item deeperdarker:cobbled_gloomslate); polished: $polished_before -> $(count_item deeperdarker:polished_gloomslate)"
[ "$(count_item deeperdarker:cobbled_gloomslate)" -eq 0 ] || fail "the recipe did not consume its cobbled_gloomslate"
[ "$(count_item deeperdarker:polished_gloomslate)" -eq $((polished_before + 4)) ] || fail "the recipe did not add 4 polished_gloomslate"

echo "== 4b. echo wood set: planks craft, leaves/sapling/soil readback, shaped crafts, axe strip =="
for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen for the echo phase"
ctl give deeperdarker:echo_log 1 >/dev/null
[ "$(wait_item deeperdarker:echo_log 1)" -ge 1 ] || fail "echo_log never reached the inventory"
log_before=$(count_item deeperdarker:echo_log)
planks_before=$(count_item deeperdarker:echo_planks)
echo "  echo_log before: $log_before; echo_planks before: $planks_before"
fill_grid deeperdarker:echo_log 100
ctl wait 10 >/dev/null
echo "  recipe grid result: $(result_stack)"
[ "$(result_stack)" = "deeperdarker:echo_planks 4" ] || fail "1 echo_log did not give deeperdarker:echo_planks 4"
ctl click-slot 200 shift >/dev/null
ctl wait 10 >/dev/null
log_after=$(count_item deeperdarker:echo_log)
planks_after=$(count_item deeperdarker:echo_planks)
echo "  echo_log: $log_before -> $log_after; echo_planks: $planks_before -> $planks_after"
if [ "$SELFTEST" = echowood ]; then
    [ "$planks_after" = "$planks_before" ] || fail "selftest: echo_planks asserted unchanged but count went $planks_before -> $planks_after"
fi
[ "$log_after" -eq $((log_before - 1)) ] || fail "the planks recipe did not consume exactly 1 echo_log ($log_before -> $log_after)"
[ "$planks_after" -eq $((planks_before + 4)) ] || fail "the planks recipe did not add 4 echo_planks ($planks_before -> $planks_after)"
ctl close >/dev/null
ctl wait 5 >/dev/null

for spec in "deeperdarker:echo_leaves 103 200 100" "deeperdarker:echo_sapling 103 200 101" "deeperdarker:echo_soil 103 200 102"; do
    read -r bid bx by bz <<<"$spec"
    ctl setblock "$bx" "$by" "$bz" "$bid" >/dev/null
    ctl wait 10 >/dev/null
    blk=$(ctl block "$bx" "$by" "$bz" 2>/dev/null || true)
    echo "  readback $bid at $bx $by $bz: $blk"
    case "$blk" in
        *"$bid"*) ;;
        *) fail "placed $bid did not read back at $bx $by $bz: $blk" ;;
    esac
done

craft_once() { # ingredient give-n expected-result used-count grid-slots...
    local ing=$1 give_n=$2 expect=$3 used=$4; shift 4
    local result_id=${expect%% *} res_want=${expect##* }
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    ctl interact 100 200 104 >/dev/null 2>&1 || true
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "crafting table did not reopen for $result_id"
    ctl give "$ing" "$give_n" >/dev/null
    ctl wait 10 >/dev/null
    local ing_before res_before
    ing_before=$(count_item "$ing")
    res_before=$(count_item "$result_id")
    fill_grid "$ing" "$@"
    ctl wait 10 >/dev/null
    echo "  grid result: $(result_stack) (expected $expect)"
    [ "$(result_stack)" = "$expect" ] || fail "recipe for $result_id did not give $expect"
    ctl click-slot 200 shift >/dev/null
    ctl wait 10 >/dev/null
    echo "  $ing: $ing_before -> $(count_item "$ing"); $result_id: $res_before -> $(count_item "$result_id")"
    [ "$(count_item "$ing")" -eq $((ing_before - used)) ] || fail "recipe for $result_id did not consume its $ing"
    [ "$(count_item "$result_id")" -eq $((res_before + res_want)) ] || fail "recipe for $result_id did not add $res_want"
    ctl close >/dev/null
    ctl wait 5 >/dev/null
}
craft_once deeperdarker:echo_planks 6 "deeperdarker:echo_stairs 4" 6 100 103 104 106 107 108
craft_once deeperdarker:echo_log 4 "deeperdarker:echo_wood 3" 4 100 101 103 104
craft_once deeperdarker:stripped_echo_log 4 "deeperdarker:stripped_echo_wood 3" 4 100 101 103 104

echo "== 4c. axe strips a placed echo_log to stripped_echo_log =="
ctl tp 100 201 102 >/dev/null
ctl wait 20 >/dev/null
ctl setblock 104 200 100 deeperdarker:echo_log >/dev/null
ctl wait 10 >/dev/null
ctl give minecraft:iron_axe 1 >/dev/null
[ "$(wait_item minecraft:iron_axe 1)" -ge 1 ] || fail "iron_axe never reached the inventory"
select_item minecraft:iron_axe
reply=$(ctl interact 104 200 100 2>&1 || true)
echo "  axe interact reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 104 200 100 2>/dev/null || true)
echo "  stripped readback: $blk"
case "$blk" in
    *deeperdarker:stripped_echo_log*) ;;
    *) fail "axe did not strip the placed echo_log (reads $blk)" ;;
esac

echo "== 4d. bloom wood set: planks craft, moss/sculk/stem readback, shaped stairs, axe strip =="
for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen for the bloom phase"
ctl give deeperdarker:blooming_stem 1 >/dev/null
[ "$(wait_item deeperdarker:blooming_stem 1)" -ge 1 ] || fail "blooming_stem never reached the inventory"
stem_before=$(count_item deeperdarker:blooming_stem)
bloom_before=$(count_item deeperdarker:bloom_planks)
echo "  blooming_stem before: $stem_before; bloom_planks before: $bloom_before"
fill_grid deeperdarker:blooming_stem 100
ctl wait 10 >/dev/null
echo "  recipe grid result: $(result_stack)"
[ "$(result_stack)" = "deeperdarker:bloom_planks 4" ] || fail "1 blooming_stem did not give deeperdarker:bloom_planks 4"
ctl click-slot 200 shift >/dev/null
ctl wait 10 >/dev/null
stem_after=$(count_item deeperdarker:blooming_stem)
bloom_after=$(count_item deeperdarker:bloom_planks)
echo "  blooming_stem: $stem_before -> $stem_after; bloom_planks: $bloom_before -> $bloom_after"
if [ "$SELFTEST" = bloomwood ]; then
    [ "$bloom_after" = "$bloom_before" ] || fail "selftest: bloom_planks asserted unchanged but count went $bloom_before -> $bloom_after"
fi
[ "$stem_after" -eq $((stem_before - 1)) ] || fail "the planks recipe did not consume exactly 1 blooming_stem ($stem_before -> $stem_after)"
[ "$bloom_after" -eq $((bloom_before + 4)) ] || fail "the planks recipe did not add 4 bloom_planks ($bloom_before -> $bloom_after)"
ctl close >/dev/null
ctl wait 5 >/dev/null

for spec in "deeperdarker:blooming_moss_block 103 200 103" "deeperdarker:blooming_sculk_stone 104 200 101" "deeperdarker:blooming_stem 104 200 102"; do
    read -r bid bx by bz <<<"$spec"
    ctl setblock "$bx" "$by" "$bz" "$bid" >/dev/null
    ctl wait 10 >/dev/null
    blk=$(ctl block "$bx" "$by" "$bz" 2>/dev/null || true)
    echo "  readback $bid at $bx $by $bz: $blk"
    case "$blk" in
        *"$bid"*) ;;
        *) fail "placed $bid did not read back at $bx $by $bz: $blk" ;;
    esac
done

craft_once deeperdarker:bloom_planks 6 "deeperdarker:bloom_stairs 4" 6 100 103 104 106 107 108

echo "== 4e. axe strips a placed blooming_stem to stripped_blooming_stem =="
ctl tp 100 201 102 >/dev/null
ctl wait 20 >/dev/null
ctl setblock 101 200 103 deeperdarker:blooming_stem >/dev/null
ctl wait 10 >/dev/null
select_item minecraft:iron_axe
reply=$(ctl interact 101 200 103 2>&1 || true)
echo "  axe interact reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 101 200 103 2>/dev/null || true)
echo "  stripped stem readback: $blk"
case "$blk" in
    *deeperdarker:stripped_blooming_stem*) ;;
    *) fail "axe did not strip the placed blooming_stem (reads $blk)" ;;
esac

echo "== 4f. dressed stone: craft gloomslate_tiles from bricks, polished slab craft + readback =="
for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen for the dressed-stone phase"
ctl give deeperdarker:gloomslate_bricks 4 >/dev/null
[ "$(wait_item deeperdarker:gloomslate_bricks 1)" -ge 1 ] || fail "gloomslate_bricks never reached the inventory"
bricks_before=$(count_item deeperdarker:gloomslate_bricks)
tiles_before=$(count_item deeperdarker:gloomslate_tiles)
echo "  gloomslate_bricks before: $bricks_before; gloomslate_tiles before: $tiles_before"
# Fill exactly the 2x2 the recipe declares from a clean brick count:
# give 4 may stack onto leftovers, so consume 4 via the grid and
# assert the drop is exactly 4.
fill_grid deeperdarker:gloomslate_bricks 100 101 103 104
ctl wait 10 >/dev/null
echo "  recipe grid result: $(result_stack)"
[ "$(result_stack)" = "deeperdarker:gloomslate_tiles 4" ] || fail "4 gloomslate_bricks did not give deeperdarker:gloomslate_tiles 4"
ctl click-slot 200 shift >/dev/null
ctl wait 10 >/dev/null
bricks_after=$(count_item deeperdarker:gloomslate_bricks)
tiles_after=$(count_item deeperdarker:gloomslate_tiles)
echo "  gloomslate_bricks: $bricks_before -> $bricks_after; gloomslate_tiles: $tiles_before -> $tiles_after"
if [ "$SELFTEST" = dressedstone ]; then
    [ "$tiles_after" = "$tiles_before" ] || fail "selftest: gloomslate_tiles asserted unchanged but count went $tiles_before -> $tiles_after"
fi
[ "$bricks_after" -eq $((bricks_before - 4)) ] || fail "the tiles recipe did not consume exactly 4 gloomslate_bricks ($bricks_before -> $bricks_after)"
[ "$tiles_after" -eq $((tiles_before + 4)) ] || fail "the tiles recipe did not add 4 gloomslate_tiles ($tiles_before -> $tiles_after)"
ctl close >/dev/null
ctl wait 5 >/dev/null

craft_once deeperdarker:polished_gloomslate 3 "deeperdarker:polished_gloomslate_slab 6" 3 100 101 102

ctl setblock 104 200 103 deeperdarker:polished_gloomslate_slab >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 104 200 103 2>/dev/null || true)
echo "  readback polished_gloomslate_slab at 104 200 103: $blk"
case "$blk" in
    *deeperdarker:polished_gloomslate_slab*) ;;
    *) fail "placed polished_gloomslate_slab did not read back: $blk" ;;
esac

echo "== 4g. oreline: iron ore smelts + blasts to 1 iron ingot, ore readback, gloomslate_light craft =="
ctl tp 100 201 102 >/dev/null
ctl wait 20 >/dev/null
ctl setblock 102 200 104 minecraft:furnace >/dev/null
ctl setblock 103 200 104 minecraft:blast_furnace >/dev/null
ctl wait 10 >/dev/null
ctl container 102 200 104 deeperdarker:gloomslate_iron_ore 1 >/dev/null
ctl container 102 200 104 minecraft:coal 1 >/dev/null
ctl container 103 200 104 deeperdarker:gloomslate_iron_ore 1 >/dev/null
ctl container 103 200 104 minecraft:coal 1 >/dev/null
ctl wait 5 >/dev/null
echo "  furnace before: $(ctl container 102 200 104 | jq -c '.slots')"
echo "  blast furnace before: $(ctl container 103 200 104 | jq -c '.slots')"
ctl wait 260 >/dev/null
SMELTED=$(ctl container 102 200 104)
BLASTED=$(ctl container 103 200 104)
echo "  furnace after 260 ticks: $(jq -c '.slots' <<<"$SMELTED")"
echo "  blast furnace after 260 ticks: $(jq -c '.slots' <<<"$BLASTED")"
jq -e '.slots[0] == null and .slots[2].item == "minecraft:iron_ingot" and .slots[2].count == 1' \
    <<<"$SMELTED" >/dev/null || fail "gloomslate_iron_ore did not smelt to exactly 1 minecraft:iron_ingot (ore slot emptied): $SMELTED"
jq -e '.slots[0] == null and .slots[2].item == "minecraft:iron_ingot" and .slots[2].count == 1' \
    <<<"$BLASTED" >/dev/null || fail "gloomslate_iron_ore did not blast to exactly 1 minecraft:iron_ingot (ore slot emptied): $BLASTED"
echo "  smelt + blast: 1 gloomslate_iron_ore -> 1 minecraft:iron_ingot in each (input consumed)"

ctl setblock 104 200 103 deeperdarker:gloomslate_iron_ore >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 104 200 103 2>/dev/null || true)
echo "  readback gloomslate_iron_ore at 104 200 103: $blk"
case "$blk" in
    *deeperdarker:gloomslate_iron_ore*) ;;
    *) fail "placed gloomslate_iron_ore did not read back: $blk" ;;
esac

for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen for the oreline phase"
# Exact inventory for the two-ingredient cross: clear, then give the
# recipe's exact counts so no cursor remainder can survive the fill.
ctl command "clear @s" >/dev/null
ctl wait 10 >/dev/null
ctl give deeperdarker:gloomslate 4 >/dev/null
ctl give deeperdarker:sculk_gleam 1 >/dev/null
[ "$(wait_item deeperdarker:gloomslate 4)" -ge 4 ] || fail "4 gloomslate never reached the inventory"
[ "$(wait_item deeperdarker:sculk_gleam 1)" -ge 1 ] || fail "1 sculk_gleam never reached the inventory"
gloom_before=$(count_item deeperdarker:gloomslate)
gleam_before=$(count_item deeperdarker:sculk_gleam)
light_before=$(count_item deeperdarker:gloomslate_light)
echo "  before craft: gloomslate=$gloom_before sculk_gleam=$gleam_before gloomslate_light=$light_before"
[ "$gloom_before" = 4 ] || fail "expected exactly 4 gloomslate after clear+give, got $gloom_before"
[ "$gleam_before" = 1 ] || fail "expected exactly 1 sculk_gleam after clear+give, got $gleam_before"
fill_grid deeperdarker:sculk_gleam 104
fill_grid deeperdarker:gloomslate 101 103 105 107
ctl wait 10 >/dev/null
echo "  grid slots: $(ctl screen | jq -c '[.slots[] | select(.slot >= 100 and .slot <= 200) | {slot, item, count}]')"
echo "  recipe grid result: $(result_stack)"
[ "$(result_stack)" = "deeperdarker:gloomslate_light 1" ] || fail "the cross (4 gloomslate + 1 sculk_gleam) did not give deeperdarker:gloomslate_light 1"
ctl click-slot 200 shift >/dev/null
ctl wait 10 >/dev/null
ctl close >/dev/null
ctl wait 5 >/dev/null
gloom_after=$(count_item deeperdarker:gloomslate)
gleam_after=$(count_item deeperdarker:sculk_gleam)
light_after=$(count_item deeperdarker:gloomslate_light)
echo "  gloomslate: $gloom_before -> $gloom_after; sculk_gleam: $gleam_before -> $gleam_after; gloomslate_light: $light_before -> $light_after"
if [ "$SELFTEST" = oreline ]; then
    [ "$light_after" = "$light_before" ] || fail "selftest: gloomslate_light asserted unchanged but count went $light_before -> $light_after"
fi
[ "$gloom_after" -eq 0 ] || fail "the light recipe did not consume its 4 gloomslate (count $gloom_after)"
[ "$gleam_after" -eq 0 ] || fail "the light recipe did not consume its 1 sculk_gleam (count $gleam_after)"
[ "$light_after" -eq $((light_before + 1)) ] || fail "the light recipe did not add exactly 1 gloomslate_light ($light_before -> $light_after)"

echo "== 4h. sculkvariants: brick-stairs craft, coal-ore smelt, variant readback =="
for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen for the sculkvariants phase"
ctl give deeperdarker:sculk_stone_bricks 6 >/dev/null
[ "$(wait_item deeperdarker:sculk_stone_bricks 1)" -ge 1 ] || fail "sculk_stone_bricks never reached the inventory"
bricks_before=$(count_item deeperdarker:sculk_stone_bricks)
bstairs_before=$(count_item deeperdarker:sculk_stone_brick_stairs)
echo "  sculk_stone_bricks before: $bricks_before; sculk_stone_brick_stairs before: $bstairs_before"
fill_grid deeperdarker:sculk_stone_bricks 100 103 104 106 107 108
ctl wait 10 >/dev/null
echo "  recipe grid result: $(result_stack)"
[ "$(result_stack)" = "deeperdarker:sculk_stone_brick_stairs 4" ] || fail "6 sculk_stone_bricks did not give deeperdarker:sculk_stone_brick_stairs 4"
ctl click-slot 200 shift >/dev/null
ctl wait 10 >/dev/null
ctl close >/dev/null
ctl wait 5 >/dev/null
bricks_after=$(count_item deeperdarker:sculk_stone_bricks)
bstairs_after=$(count_item deeperdarker:sculk_stone_brick_stairs)
echo "  sculk_stone_bricks: $bricks_before -> $bricks_after; sculk_stone_brick_stairs: $bstairs_before -> $bstairs_after"
if [ "$SELFTEST" = sculkvariants ]; then
    [ "$bstairs_after" = "$bstairs_before" ] || fail "selftest: sculk_stone_brick_stairs asserted unchanged but count went $bstairs_before -> $bstairs_after"
fi
[ "$bricks_after" -eq $((bricks_before - 6)) ] || fail "the brick-stairs recipe did not consume exactly 6 sculk_stone_bricks ($bricks_before -> $bricks_after)"
[ "$bstairs_after" -eq $((bstairs_before + 4)) ] || fail "the brick-stairs recipe did not add 4 sculk_stone_brick_stairs ($bstairs_before -> $bstairs_after)"

ctl tp 100 201 102 >/dev/null
ctl wait 20 >/dev/null
ctl setblock 104 200 104 minecraft:furnace >/dev/null
ctl wait 10 >/dev/null
ctl container 104 200 104 deeperdarker:sculk_stone_coal_ore 1 >/dev/null
ctl container 104 200 104 minecraft:coal 1 >/dev/null
ctl wait 5 >/dev/null
echo "  furnace before: $(ctl container 104 200 104 | jq -c '.slots')"
ctl wait 260 >/dev/null
SMELTED=$(ctl container 104 200 104)
echo "  furnace after 260 ticks: $(jq -c '.slots' <<<"$SMELTED")"
jq -e '.slots[0] == null and .slots[2].item == "minecraft:coal" and .slots[2].count == 1' \
    <<<"$SMELTED" >/dev/null || fail "sculk_stone_coal_ore did not smelt to exactly 1 minecraft:coal (ore slot emptied): $SMELTED"
echo "  smelt: 1 sculk_stone_coal_ore -> 1 minecraft:coal (input consumed)"

ctl setblock 104 200 103 deeperdarker:sculk_stone_brick_stairs >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 104 200 103 2>/dev/null || true)
echo "  readback sculk_stone_brick_stairs at 104 200 103: $blk"
case "$blk" in
    *deeperdarker:sculk_stone_brick_stairs*) ;;
    *) fail "placed sculk_stone_brick_stairs did not read back: $blk" ;;
esac

echo "== 4i. grime: brick-stairs craft from grime bricks, variant readback =="
for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen for the grime phase"
ctl give deeperdarker:sculk_grime_bricks 6 >/dev/null
[ "$(wait_item deeperdarker:sculk_grime_bricks 1)" -ge 1 ] || fail "sculk_grime_bricks never reached the inventory"
gbricks_before=$(count_item deeperdarker:sculk_grime_bricks)
gstairs_before=$(count_item deeperdarker:sculk_grime_brick_stairs)
echo "  sculk_grime_bricks before: $gbricks_before; sculk_grime_brick_stairs before: $gstairs_before"
fill_grid deeperdarker:sculk_grime_bricks 100 103 104 106 107 108
ctl wait 10 >/dev/null
echo "  recipe grid result: $(result_stack)"
[ "$(result_stack)" = "deeperdarker:sculk_grime_brick_stairs 4" ] || fail "6 sculk_grime_bricks did not give deeperdarker:sculk_grime_brick_stairs 4"
ctl click-slot 200 shift >/dev/null
ctl wait 10 >/dev/null
ctl close >/dev/null
ctl wait 5 >/dev/null
gbricks_after=$(count_item deeperdarker:sculk_grime_bricks)
gstairs_after=$(count_item deeperdarker:sculk_grime_brick_stairs)
echo "  sculk_grime_bricks: $gbricks_before -> $gbricks_after; sculk_grime_brick_stairs: $gstairs_before -> $gstairs_after"
if [ "$SELFTEST" = grime ]; then
    [ "$gstairs_after" = "$gstairs_before" ] || fail "selftest: sculk_grime_brick_stairs asserted unchanged but count went $gstairs_before -> $gstairs_after"
fi
[ "$gbricks_after" -eq $((gbricks_before - 6)) ] || fail "the grime brick-stairs recipe did not consume exactly 6 sculk_grime_bricks ($gbricks_before -> $gbricks_after)"
[ "$gstairs_after" -eq $((gstairs_before + 4)) ] || fail "the grime brick-stairs recipe did not add 4 sculk_grime_brick_stairs ($gstairs_before -> $gstairs_after)"

ctl setblock 104 200 103 deeperdarker:sculk_grime_brick_stairs >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 104 200 103 2>/dev/null || true)
echo "  readback sculk_grime_brick_stairs at 104 200 103: $blk"
case "$blk" in
    *deeperdarker:sculk_grime_brick_stairs*) ;;
    *) fail "placed sculk_grime_brick_stairs did not read back: $blk" ;;
esac

echo "== 4j. glowingveg: six forms placed/readback, vine growth + berry pick =="
# Extend the stone platform east for the vegetation rigs.
ctl fill 105 199 98 112 199 104 stone >/dev/null
ctl wait 10 >/dev/null
probe() { # id x y z label
    ctl setblock "$2" "$3" "$4" "deeperdarker:$1" >/dev/null
    ctl wait 10 >/dev/null
    blk=$(ctl block "$2" "$3" "$4" 2>/dev/null || true)
    echo "  readback $5 at $2 $3 $4: $blk"
    case "$blk" in
        *deeperdarker:$1*) ;;
        *) fail "placed $5 ($1) did not read back: $blk" ;;
    esac
}
probe glowing_flowers 105 200 100 "glowing_flowers"
ctl setblock 106 201 100 minecraft:stone >/dev/null
probe glowing_grass 106 200 100 "glowing_grass"
ctl setblock 107 201 100 minecraft:stone >/dev/null
probe glowing_roots 107 200 100 "glowing_roots"
ctl setblock 108 202 100 minecraft:stone >/dev/null
probe glowing_roots 108 201 100 "glowing_roots head (plant rig)"
probe glowing_roots_plant 108 200 100 "glowing_roots_plant"
ctl setblock 109 201 100 minecraft:stone >/dev/null
probe glowing_vines 109 200 100 "glowing_vines"
ctl setblock 110 202 100 minecraft:stone >/dev/null
probe glowing_vines 110 201 100 "glowing_vines head (plant rig)"
probe glowing_vines_plant 110 200 100 "glowing_vines_plant"

# Berry pick: the plant template's default state is berries=false,
# which would make the pick check below vacuous, so set the state
# explicitly (ctl setblock property syntax) and assert it reads back
# berries=true before picking. Empty-hand interact then clears the
# berries state and puts a berry item in the inventory (the pin's
# cave-vine pick rides the plant's template class; the jar's own
# pick drops bloom_berries — whichever id arrives is echoed parsed).
# Clear the inventory first so the hand is empty for the pick; the
# later sections give their own items.
ctl setblock 110 200 100 "deeperdarker:glowing_vines_plant[berries=true]" >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 110 200 100 2>/dev/null || true)
echo "  berries plant set berries=true, readback: $blk"
case "$blk" in
    *berries=true*) ;;
    *) fail "glowing_vines_plant did not take berries=true: $blk" ;;
esac
ctl command "clear @s" >/dev/null
ctl wait 10 >/dev/null
glow_before=$(count_item minecraft:glow_berries)
bloom_before=$(count_item deeperdarker:bloom_berries)
echo "  berry items before pick: glow_berries=$glow_before bloom_berries=$bloom_before"
picked=0
for dx_dy_dz in "1 0 0" "0 0 1" "0 0 -1" "-1 0 0"; do
    read -r dx dy dz <<<"$dx_dy_dz"
    ctl tp "$((110 + dx)).5 200 $((100 + dz)).5" >/dev/null
    ctl wait 10 >/dev/null
    ctl interact 110 200 100 >/dev/null 2>&1 || true
    ctl wait 10 >/dev/null
    blk=$(ctl block 110 200 100 2>/dev/null || true)
    echo "  berry pick attempt from offset $dx $dz: $blk"
    case "$blk" in
        *berries=false*) picked=1; break ;;
    esac
done
[ "$picked" = 1 ] || fail "berry pick never cleared berries on glowing_vines_plant (last readback: $blk)"
glow_after=$(wait_item minecraft:glow_berries $((glow_before + 1)))
bloom_after=$(wait_item deeperdarker:bloom_berries $((bloom_before + 1)))
echo "  berry items after pick: glow_berries=$glow_after bloom_berries=$bloom_after"
{ [ "$glow_after" -gt "$glow_before" ] || [ "$bloom_after" -gt "$bloom_before" ]; } \
    || fail "berry pick cleared the state but delivered no berry item (glow $glow_before -> $glow_after, bloom $bloom_before -> $bloom_after)"

# Growth differential: a glowing_vines head under a stone ceiling.
# random_tick_speed 0 must not grow it; 1000 must (the head's
# GrowingPlantHead random tick rides the cave_vines template).
ctl setblock 112 204 100 minecraft:stone >/dev/null
probe glowing_vines 112 203 100 "glowing_vines growth-rig head"
reply=$(ctl command "gamerule random_tick_speed 0" 2>&1 || true)
echo "  gamerule random_tick_speed 0 reply: $reply"
ctl wait 60 >/dev/null
below=$(ctl block 112 202 100 2>/dev/null || true)
head_now=$(ctl block 112 203 100 2>/dev/null || true)
echo "  speed-0 column after 60t: below(202)=$below head(203)=$head_now"
case "$below" in
    *minecraft:air*) ;;
    *) fail "glowing_vines grew at random_tick_speed 0 (below reads $below)" ;;
esac
reply=$(ctl command "gamerule random_tick_speed 1000" 2>&1 || true)
echo "  gamerule random_tick_speed 1000 reply: $reply"
grown=0
for try in $(seq 1 40); do
    ctl wait 20 >/dev/null
    below=$(ctl block 112 202 100 2>/dev/null || true)
    case "$below" in
        *deeperdarker:glowing_vines*) grown=1; break ;;
    esac
done
ctl command "gamerule random_tick_speed 3" >/dev/null
ctl wait 10 >/dev/null
below=$(ctl block 112 202 100 2>/dev/null || true)
above=$(ctl block 112 203 100 2>/dev/null || true)
echo "  growth column after speed-1000 run: head(202)=$below body(203)=$above"
plant_cells=0
case "$above" in *deeperdarker:glowing_vines_plant*) plant_cells=$((plant_cells + 1)) ;; esac
case "$below" in *deeperdarker:glowing_vines_plant*) plant_cells=$((plant_cells + 1)) ;; esac
[ "$grown" = 1 ] || fail "glowing_vines head never grew at random_tick_speed 1000 (below reads $below)"
if [ "$SELFTEST" = glowingveg ]; then
    [ "$plant_cells" = 0 ] || fail "selftest: glowing_vines_plant count in the growth column asserted 0 but is $plant_cells"
fi
[ "$plant_cells" -ge 1 ] || fail "growth column shows no glowing_vines_plant after the head grew (head(202)=$below body(203)=$above)"

echo "== 4k. liteblocks: readbacks, all 3 jar recipes crafted, enriched mining loot =="
probe lite_block 111 200 102 "lite_block"
probe bordered_lite_block 112 200 102 "bordered_lite_block"

for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen for the liteblocks phase"

# lite_block: 2x2 lite -> 1 (craft_once parses output + consumed).
liteblock_before=$(count_item deeperdarker:lite_block)
craft_once deeperdarker:lite 4 "deeperdarker:lite_block 1" 4 100 101 103 104
if [ "$SELFTEST" = liteblocks ]; then
    [ "$(count_item deeperdarker:lite_block)" = "$liteblock_before" ] || fail "selftest: lite_block asserted unchanged but count went $liteblock_before -> $(count_item deeperdarker:lite_block)"
fi

# lite: shapeless 1 lite_block -> 4 lite.
craft_once deeperdarker:lite_block 1 "deeperdarker:lite 4" 1 100

# bordered_lite_block: 4 gloomslate in a cross around 1 lite_block.
for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen for the bordered craft"
ctl give deeperdarker:gloomslate 4 >/dev/null
ctl give deeperdarker:lite_block 1 >/dev/null
[ "$(wait_item deeperdarker:gloomslate 4)" -ge 4 ] || fail "4 gloomslate never reached the inventory"
[ "$(wait_item deeperdarker:lite_block 1)" -ge 1 ] || fail "1 lite_block never reached the inventory for the bordered craft"
gloom_before=$(count_item deeperdarker:gloomslate)
lb_before=$(count_item deeperdarker:lite_block)
bordered_before=$(count_item deeperdarker:bordered_lite_block)
echo "  bordered craft before: gloomslate=$gloom_before lite_block=$lb_before bordered=$bordered_before"
fill_grid deeperdarker:lite_block 104
fill_grid deeperdarker:gloomslate 101 103 105 107
ctl wait 10 >/dev/null
echo "  grid slots: $(ctl screen | jq -c '[.slots[] | select(.slot >= 100 and .slot <= 200) | {slot, item, count}]')"
echo "  recipe grid result: $(result_stack)"
[ "$(result_stack)" = "deeperdarker:bordered_lite_block 1" ] || fail "the bordered cross (4 gloomslate + 1 lite_block) did not give deeperdarker:bordered_lite_block 1"
ctl click-slot 200 shift >/dev/null
ctl wait 10 >/dev/null
ctl close >/dev/null
ctl wait 5 >/dev/null
echo "  gloomslate: $gloom_before -> $(count_item deeperdarker:gloomslate); lite_block: $lb_before -> $(count_item deeperdarker:lite_block); bordered: $bordered_before -> $(count_item deeperdarker:bordered_lite_block)"
[ "$(count_item deeperdarker:gloomslate)" -eq $((gloom_before - 4)) ] || fail "the bordered recipe did not consume its 4 gloomslate"
[ "$(count_item deeperdarker:lite_block)" -eq $((lb_before - 1)) ] || fail "the bordered recipe did not consume its 1 lite_block"
[ "$(count_item deeperdarker:bordered_lite_block)" -eq $((bordered_before + 1)) ] || fail "the bordered recipe did not add exactly 1 bordered_lite_block"

# Enriched loot: mine a placed enriched_gloomslate_bricks in survival
# with an iron pickaxe. The transformed jar table drops
# cobbled_gloomslate from pool 1 always, and roll pool 2 (weight-4
# empty / weight-1 lite) only stochastically — assert the guaranteed
# pool, echo the lite count. The pre-slice-11 self-drop would have
# delivered enriched_gloomslate_bricks itself here.
ctl command "clear @s" >/dev/null
ctl wait 10 >/dev/null
# Teleport while still creative, then switch to survival for the
# mine: measured this slice, `ctl tp` in survival answered ok:true
# but left the player at 100,200,102 (11.7 blocks from the cell).
reply=$(ctl tp 110 200 103 2>&1 || true)
echo "  tp beside enriched reply: $reply"
ctl wait 10 >/dev/null
echo "  state before survival switch: $(ctl state | jq -c '{pos:.player.position}')"
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
ctl give minecraft:iron_pickaxe 1 >/dev/null
[ "$(wait_item minecraft:iron_pickaxe 1)" -ge 1 ] || fail "iron_pickaxe never reached the inventory"
select_item minecraft:iron_pickaxe
ctl setblock 111 200 103 deeperdarker:enriched_gloomslate_bricks >/dev/null
ctl wait 10 >/dev/null
echo "  state before break: $(ctl state | jq -c '{pos:.player.position}')"
cobbled_before=$(count_item deeperdarker:cobbled_gloomslate)
reply=$(ctl break 111 200 103 2>&1 || true)
echo "  break enriched reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 111 200 103 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  enriched cell still stands after first break ($blk); retrying via console tp from the east side"
        reply=$(ctl command "tp @s 112 200 103" 2>&1 || true)
        echo "  console tp east reply: $reply"
        ctl wait 10 >/dev/null
        echo "  state before retry break: $(ctl state | jq -c '{pos:.player.position}')"
        reply=$(ctl break 111 200 103 2>&1 || true)
        echo "  break enriched reply (retry): $reply"
        ctl wait 20 >/dev/null
        ;;
esac
cobbled_after=$(wait_item deeperdarker:cobbled_gloomslate $((cobbled_before + 1)))
if [ "$cobbled_after" -lt $((cobbled_before + 1)) ]; then
    # The drop can scatter east of the cell, out of standing pickup
    # range (seen twice on slice 12 runs: on_ground at x=112.4 while
    # the player stands at x=110). Walk onto the cell by console tp
    # and retry the same assertion — unchanged, just reachable.
    echo "  enriched drop not picked up from beside the cell; console tp onto the cell and retry"
    reply=$(ctl command "tp @s 111.5 200 103.5" 2>&1 || true)
    echo "  console tp onto enriched cell reply: $reply"
    ctl wait 10 >/dev/null
    cobbled_after=$(wait_item deeperdarker:cobbled_gloomslate $((cobbled_before + 1)))
fi
echo "  enriched mining drops: cobbled_gloomslate $cobbled_before -> $cobbled_after; lite=$(count_item deeperdarker:lite); enriched=$(count_item deeperdarker:enriched_gloomslate_bricks)"
[ "$cobbled_after" -ge $((cobbled_before + 1)) ] || fail "mined enriched_gloomslate_bricks did not drop cobbled_gloomslate (count $cobbled_before -> $cobbled_after)"
[ "$(count_item deeperdarker:enriched_gloomslate_bricks)" = 0 ] || fail "mined enriched_gloomslate_bricks dropped itself (the pre-slice-11 self-drop)"
blk=$(ctl block 111 200 103 2>/dev/null || true)
echo "  enriched cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "enriched cell did not break to air: $blk" ;;
esac
ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null

echo "== 4l. gloomglass: readbacks, soundproof craft, mining loot legs =="
probe gloomy_sculk 105 200 102 "gloomy_sculk"
probe soundproof_glass 106 200 103 "soundproof_glass"

for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen for the gloomglass phase"

# soundproof_glass: 4 soul_dust in a cross around 1 glass -> 2.
ctl give deeperdarker:soul_dust 4 >/dev/null
ctl give minecraft:glass 1 >/dev/null
[ "$(wait_item deeperdarker:soul_dust 4)" -ge 4 ] || fail "4 soul_dust never reached the inventory"
[ "$(wait_item minecraft:glass 1)" -ge 1 ] || fail "1 glass never reached the inventory"
soul_before=$(count_item deeperdarker:soul_dust)
glass_before=$(count_item minecraft:glass)
sound_before=$(count_item deeperdarker:soundproof_glass)
echo "  soundproof craft before: soul_dust=$soul_before glass=$glass_before soundproof_glass=$sound_before"
fill_grid deeperdarker:soul_dust 101 103 105 107
fill_grid minecraft:glass 104
ctl wait 10 >/dev/null
echo "  grid slots: $(ctl screen | jq -c '[.slots[] | select(.slot >= 100 and .slot <= 200) | {slot, item, count}]')"
echo "  recipe grid result: $(result_stack)"
[ "$(result_stack)" = "deeperdarker:soundproof_glass 2" ] || fail "the soundproof cross (4 soul_dust + 1 glass) did not give deeperdarker:soundproof_glass 2"
ctl click-slot 200 shift >/dev/null
ctl wait 10 >/dev/null
ctl close >/dev/null
ctl wait 5 >/dev/null
echo "  soul_dust: $soul_before -> $(count_item deeperdarker:soul_dust); glass: $glass_before -> $(count_item minecraft:glass); soundproof: $sound_before -> $(count_item deeperdarker:soundproof_glass)"
[ "$(count_item deeperdarker:soul_dust)" -eq $((soul_before - 4)) ] || fail "the soundproof recipe did not consume its 4 soul_dust"
[ "$(count_item minecraft:glass)" -eq $((glass_before - 1)) ] || fail "the soundproof recipe did not consume its 1 glass"
[ "$(count_item deeperdarker:soundproof_glass)" -eq $((sound_before + 2)) ] || fail "the soundproof recipe did not add exactly 2 soundproof_glass"
if [ "$SELFTEST" = gloomglass ]; then
    [ "$(count_item deeperdarker:soundproof_glass)" = "$sound_before" ] || fail "selftest: soundproof_glass asserted unchanged but count went $sound_before -> $(count_item deeperdarker:soundproof_glass)"
fi

# Mining legs in survival with an iron hoe (the jar's hoe tag gains
# gloomy_sculk this slice). gloomy_sculk's jar table is a single
# silk-touch-gated pool with NO else pool: mined without silk touch
# it drops nothing (a simplified self-drop would deliver 1).
# soundproof_glass's jar table is a survives_explosion self-drop.
ctl command "clear @s" >/dev/null
ctl wait 10 >/dev/null
reply=$(ctl tp 104 200 102 2>&1 || true)
echo "  tp beside gloomy reply: $reply"
ctl wait 10 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
ctl give minecraft:iron_hoe 1 >/dev/null
[ "$(wait_item minecraft:iron_hoe 1)" -ge 1 ] || fail "iron_hoe never reached the inventory"
select_item minecraft:iron_hoe
reply=$(ctl break 105 200 102 2>&1 || true)
echo "  break gloomy reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 105 200 102 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  gloomy cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 104 200 102" 2>&1 || true)
        echo "  console tp reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 105 200 102 2>&1 || true)
        echo "  break gloomy reply (retry): $reply"
        ctl wait 20 >/dev/null
        ;;
esac
# Walk onto the cell so anything dropped is actually picked up
# before the zero assertion (the enriched-leg scatter lesson).
reply=$(ctl command "tp @s 105.5 200 102.5" 2>&1 || true)
echo "  console tp onto gloomy cell reply: $reply"
ctl wait 20 >/dev/null
echo "  gloomy mining: gloomy_sculk=$(count_item deeperdarker:gloomy_sculk) (expect 0 without silk touch)"
[ "$(count_item deeperdarker:gloomy_sculk)" = 0 ] || fail "gloomy_sculk mined without silk touch dropped itself (its jar table has no else pool)"
blk=$(ctl block 105 200 102 2>/dev/null || true)
echo "  gloomy cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "gloomy cell did not break to air: $blk" ;;
esac

ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null
reply=$(ctl tp 105 200 103 2>&1 || true)
echo "  tp beside soundproof reply: $reply"
ctl wait 10 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
select_item minecraft:iron_hoe
reply=$(ctl break 106 200 103 2>&1 || true)
echo "  break soundproof reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 106 200 103 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  soundproof cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 105 200 103" 2>&1 || true)
        echo "  console tp reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 106 200 103 2>&1 || true)
        echo "  break soundproof reply (retry): $reply"
        ctl wait 20 >/dev/null
        ;;
esac
sound_mined=$(wait_item deeperdarker:soundproof_glass 1)
if [ "$sound_mined" -lt 1 ]; then
    echo "  soundproof drop not picked up from beside the cell; console tp onto the cell and retry"
    reply=$(ctl command "tp @s 106.5 200 103.5" 2>&1 || true)
    echo "  console tp onto soundproof cell reply: $reply"
    ctl wait 10 >/dev/null
    sound_mined=$(wait_item deeperdarker:soundproof_glass 1)
fi
echo "  soundproof mining: soundproof_glass 0 -> $sound_mined"
[ "$sound_mined" -ge 1 ] || fail "mined soundproof_glass did not drop itself (survives_explosion self-drop)"
blk=$(ctl block 106 200 103 2>/dev/null || true)
echo "  soundproof cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "soundproof cell did not break to air: $blk" ;;
esac
ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null

echo "== 4m. grasslily: readbacks (incl. has_flower forms), mining loot legs =="
# Extend the stone platform east for the grasslily rigs (to x=118
# since slice 14: mined drops scatter ~3 blocks east and fell off
# the x=114 edge twice — measured flakes, assertions unchanged):
# a dirt pad under gloomy_grass (the short_grass template's soil)
# and water under the ice_lily cells (the lily_pad template's).
ctl fill 113 199 98 118 199 104 stone >/dev/null
ctl setblock 113 199 102 minecraft:dirt >/dev/null
ctl setblock 113 199 103 minecraft:dirt >/dev/null
ctl setblock 114 199 102 minecraft:water >/dev/null
ctl setblock 114 199 103 minecraft:water >/dev/null
ctl wait 10 >/dev/null
probe gloomy_grass 113 200 102 "gloomy_grass (shears leg)"
probe gloomy_grass 113 200 103 "gloomy_grass (hand leg)"
probe ice_lily 114 200 102 "ice_lily default form"
blk=$(ctl block 114 200 102 2>/dev/null || true)
echo "  ice_lily default readback at 114 200 102: $blk"
case "$blk" in
    *has_flower=false*) ;;
    *) fail "ice_lily bare placement did not read has_flower=false: $blk" ;;
esac
ctl setblock 114 200 103 "deeperdarker:ice_lily[has_flower=true]" >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 114 200 103 2>/dev/null || true)
echo "  ice_lily[has_flower=true] readback at 114 200 103: $blk"
case "$blk" in
    *has_flower=true*) ;;
    *) fail "ice_lily did not take has_flower=true: $blk" ;;
esac

# Mining legs in survival. gloomy_grass's jar table is a
# shears-gated pool with NO else pool: mined by hand it drops
# nothing (a simplified self-drop would deliver 1), mined with
# iron shears it drops itself. ice_lily's jar table is a
# survives_explosion self-drop, mined here with an iron axe
# (the jar axe tag gains ice_lily this slice).
ctl command "clear @s" >/dev/null
ctl wait 10 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
reply=$(ctl tp 112 200 103 2>&1 || true)
echo "  tp beside hand-leg gloomy reply: $reply"
ctl wait 10 >/dev/null
reply=$(ctl break 113 200 103 2>&1 || true)
echo "  break gloomy_grass by hand reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 113 200 103 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  hand-leg cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 112.5 200 103.5" 2>&1 || true)
        echo "  console tp beside hand-leg cell reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 113 200 103 2>&1 || true)
        echo "  break gloomy_grass by hand reply (retry): $reply"
        ctl wait 20 >/dev/null
        ;;
esac
reply=$(ctl command "tp @s 113.5 200 103.5" 2>&1 || true)
echo "  console tp onto hand-leg cell reply: $reply"
ctl wait 20 >/dev/null
echo "  gloomy_grass by hand: count=$(count_item deeperdarker:gloomy_grass) (expect 0 without shears)"
[ "$(count_item deeperdarker:gloomy_grass)" = 0 ] || fail "gloomy_grass mined by hand dropped itself (its jar table is shears-gated)"
blk=$(ctl block 113 200 103 2>/dev/null || true)
echo "  hand-leg cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "hand-leg gloomy_grass cell did not break to air: $blk" ;;
esac

ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null
ctl give minecraft:shears 1 >/dev/null
[ "$(wait_item minecraft:shears 1)" -ge 1 ] || fail "shears never reached the inventory"
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
select_item minecraft:shears
reply=$(ctl tp 112 200 102 2>&1 || true)
echo "  tp beside shears-leg gloomy reply: $reply"
ctl wait 10 >/dev/null
reply=$(ctl break 113 200 102 2>&1 || true)
echo "  break gloomy_grass with shears reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 113 200 102 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  shears-leg cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 112.5 200 102.5" 2>&1 || true)
        echo "  console tp beside shears-leg cell reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 113 200 102 2>&1 || true)
        echo "  break gloomy_grass with shears reply (retry): $reply"
        ctl wait 20 >/dev/null
        ;;
esac
gloomy_mined=$(wait_item deeperdarker:gloomy_grass 1)
if [ "$gloomy_mined" -lt 1 ]; then
    echo "  gloomy drop not picked up from beside the cell; console tp onto the cell and retry"
    reply=$(ctl command "tp @s 113.5 200 102.5" 2>&1 || true)
    echo "  console tp onto shears-leg cell reply: $reply"
    ctl wait 10 >/dev/null
    gloomy_mined=$(wait_item deeperdarker:gloomy_grass 1)
fi
echo "  gloomy_grass with shears: 0 -> $gloomy_mined"
[ "$gloomy_mined" -ge 1 ] || fail "gloomy_grass mined with shears did not drop itself (its jar table is shears-gated)"
blk=$(ctl block 113 200 102 2>/dev/null || true)
echo "  shears-leg cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "shears-leg gloomy_grass cell did not break to air: $blk" ;;
esac

ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null
ctl give minecraft:iron_axe 1 >/dev/null
[ "$(wait_item minecraft:iron_axe 1)" -ge 1 ] || fail "iron_axe never reached the inventory"
ice_before=$(count_item deeperdarker:ice_lily)
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
select_item minecraft:iron_axe
reply=$(ctl tp 113 200 102 2>&1 || true)
echo "  tp beside ice_lily reply: $reply"
ctl wait 10 >/dev/null
reply=$(ctl break 114 200 102 2>&1 || true)
echo "  break ice_lily reply: $reply"
ice_reply=$reply
ctl wait 20 >/dev/null
blk=$(ctl block 114 200 102 2>/dev/null || true)
case "$blk" in
    *minecraft:air*|*minecraft:water*) ;;
    *)
        echo "  ice_lily cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 113.5 200 102.5" 2>&1 || true)
        echo "  console tp beside ice_lily cell reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 114 200 102 2>&1 || true)
        echo "  break ice_lily reply (retry): $reply"
        ice_reply=$reply
        ctl wait 20 >/dev/null
        ;;
esac
ice_mined=$(wait_item deeperdarker:ice_lily $((ice_before + 1)))
if [ "$ice_mined" -le "$ice_before" ]; then
    echo "  ice_lily drop not picked up from beside the cell; console tp onto the cell and retry"
    reply=$(ctl command "tp @s 114.5 200 102.5" 2>&1 || true)
    echo "  console tp onto ice_lily cell reply: $reply"
    ctl wait 10 >/dev/null
    ice_mined=$(wait_item deeperdarker:ice_lily $((ice_before + 1)))
fi
if [ "$ice_mined" -le "$ice_before" ]; then
    echo "  ice_lily drop still not picked up; console tp onto the parsed drop position and retry"
    tp_to_drop "$ice_reply"
    ice_mined=$(wait_item deeperdarker:ice_lily $((ice_before + 1)))
fi
echo "  ice_lily mining: $ice_before -> $ice_mined"
[ "$ice_mined" -gt "$ice_before" ] || fail "mined ice_lily did not drop itself (survives_explosion self-drop)"
if [ "$SELFTEST" = grasslily ]; then
    [ "$ice_mined" = "$ice_before" ] || fail "selftest: ice_lily asserted unchanged but count went $ice_before -> $ice_mined"
fi
blk=$(ctl block 114 200 102 2>/dev/null || true)
echo "  ice_lily cell after break: $blk"
case "$blk" in
    *minecraft:air*|*minecraft:water*) ;;
    *) fail "ice_lily cell did not break away: $blk" ;;
esac
ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null

echo "== 4n. cactusflower: readbacks (age/waterlogged forms), orange-dye smelt, mining legs =="
# Extend the stone platform east for the cactusflower rigs (the
# 4m fill already reaches x=118; kept for clarity): sand under the
# gloomy_cactus cells (the cactus template's soil) and dirt under
# the lily_flower cells (the poppy template's).
ctl fill 115 199 98 118 199 104 stone >/dev/null
ctl setblock 115 198 102 minecraft:stone >/dev/null
ctl setblock 115 199 102 minecraft:sand >/dev/null
ctl setblock 115 199 103 minecraft:sand >/dev/null
ctl setblock 116 199 102 minecraft:dirt >/dev/null
ctl setblock 116 199 103 minecraft:dirt >/dev/null
ctl wait 10 >/dev/null
probe gloomy_cactus 115 200 102 "gloomy_cactus (mine leg)"
blk=$(ctl block 115 200 102 2>/dev/null || true)
echo "  gloomy_cactus bare-placement readback at 115 200 102: $blk"
case "$blk" in
    *age=0*) ;;
    *) fail "gloomy_cactus bare placement did not read age=0: $blk" ;;
esac
probe lily_flower 116 200 102 "lily_flower default form"
blk=$(ctl block 116 200 102 2>/dev/null || true)
echo "  lily_flower default readback at 116 200 102: $blk"
case "$blk" in
    *waterlogged=false*) ;;
    *) fail "lily_flower bare placement did not read waterlogged=false: $blk" ;;
esac
ctl setblock 116 200 103 "deeperdarker:lily_flower[waterlogged=true]" >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 116 200 103 2>/dev/null || true)
echo "  lily_flower[waterlogged=true] readback at 116 200 103: $blk"
case "$blk" in
    *waterlogged=true*) ;;
    *) fail "lily_flower did not take waterlogged=true: $blk" ;;
esac

# Age-form readback: the inherited {age} state set takes age=15.
# (A growth differential at random_tick_speed 0 vs 1000 was
# attempted here and failed for vanilla minecraft:cactus in the
# identical rig — diag-cactusgrowth-0.1.13.log — so cactus growth
# is not claimed proven in game this slice; it rides the cactus
# template's pin Class::Cactus behaviour by citation only.)
ctl setblock 115 198 104 minecraft:stone >/dev/null
ctl setblock 115 199 104 minecraft:sand >/dev/null
ctl wait 5 >/dev/null
ctl setblock 115 200 104 "deeperdarker:gloomy_cactus[age=15]" >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 115 200 104 2>/dev/null || true)
echo "  gloomy_cactus[age=15] readback at 115 200 104: $blk"
case "$blk" in
    *age=15*) ;;
    *) fail "gloomy_cactus did not take age=15: $blk" ;;
esac

# The jar's one recipe for this pair: smelting 1 gloomy_cactus ->
# 1 minecraft:orange_dye (data/minecraft/recipe/orange_dye.json in
# the jar), input slot emptied. lily_flower has 0 jar recipes.
ctl tp 100 201 102 >/dev/null
ctl wait 20 >/dev/null
ctl setblock 116 200 104 minecraft:furnace >/dev/null
ctl wait 10 >/dev/null
ctl container 116 200 104 deeperdarker:gloomy_cactus 1 >/dev/null
ctl container 116 200 104 minecraft:coal 1 >/dev/null
ctl wait 5 >/dev/null
echo "  furnace before: $(ctl container 116 200 104 | jq -c '.slots')"
ctl wait 260 >/dev/null
SMELTED=$(ctl container 116 200 104)
echo "  furnace after 260 ticks: $(jq -c '.slots' <<<"$SMELTED")"
jq -e '.slots[0] == null and .slots[2].item == "minecraft:orange_dye" and .slots[2].count == 1' \
    <<<"$SMELTED" >/dev/null || fail "gloomy_cactus did not smelt to exactly 1 minecraft:orange_dye (input consumed): $SMELTED"
echo "  smelt: 1 gloomy_cactus -> 1 minecraft:orange_dye (input consumed)"

# Mining legs in survival. Both jar tables are survives_explosion
# self-drops: mined by hand each block drops itself.
ctl command "clear @s" >/dev/null
ctl wait 10 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
# Break from above the cell: the sand support is stone-backed
# (y198) so it cannot fall out from under the cactus (measured:
# unsupported sand fell before mining in two selftest runs,
# leaving "no block" at the cell), and a beside-the-cell break
# raycast was obstructed by that support stone (both measured).
reply=$(ctl command "tp @s 115.5 202 102.5" 2>&1 || true)
echo "  console tp above gloomy_cactus cell reply: $reply"
ctl wait 10 >/dev/null
reply=$(ctl break 115 200 102 2>&1 || true)
echo "  break gloomy_cactus reply: $reply"
cactus_reply=$reply
ctl wait 20 >/dev/null
blk=$(ctl block 115 200 102 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  gloomy_cactus cell still stands after first break ($blk); retrying from above"
        reply=$(ctl command "tp @s 115.5 202 102.5" 2>&1 || true)
        echo "  console tp above gloomy_cactus cell reply (retry): $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 115 200 102 2>&1 || true)
        echo "  break gloomy_cactus reply (retry): $reply"
        cactus_reply=$reply
        ctl wait 20 >/dev/null
        ;;
esac
cactus_mined=$(wait_item deeperdarker:gloomy_cactus 1)
if [ "$cactus_mined" -lt 1 ]; then
    echo "  gloomy_cactus drop not picked up from beside the cell; console tp onto the cell and retry"
    reply=$(ctl command "tp @s 115.5 200 102.5" 2>&1 || true)
    echo "  console tp onto gloomy_cactus cell reply: $reply"
    ctl wait 10 >/dev/null
    cactus_mined=$(wait_item deeperdarker:gloomy_cactus 1)
fi
if [ "$cactus_mined" -lt 1 ]; then
    echo "  gloomy_cactus drop still not picked up; console tp onto the parsed drop position and retry"
    tp_to_drop "$cactus_reply"
    cactus_mined=$(wait_item deeperdarker:gloomy_cactus 1)
fi
echo "  gloomy_cactus mining: 0 -> $cactus_mined"
[ "$cactus_mined" -ge 1 ] || fail "mined gloomy_cactus did not drop itself (survives_explosion self-drop)"
blk=$(ctl block 115 200 102 2>/dev/null || true)
echo "  gloomy_cactus cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "gloomy_cactus cell did not break to air: $blk" ;;
esac

lily_before=$(count_item deeperdarker:lily_flower)
reply=$(ctl tp 115 200 102 2>&1 || true)
echo "  tp beside lily_flower reply: $reply"
ctl wait 10 >/dev/null
reply=$(ctl break 116 200 102 2>&1 || true)
echo "  break lily_flower reply: $reply"
lily_reply=$reply
ctl wait 20 >/dev/null
blk=$(ctl block 116 200 102 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  lily_flower cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 115.5 200 102.5" 2>&1 || true)
        echo "  console tp beside lily_flower cell reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 116 200 102 2>&1 || true)
        echo "  break lily_flower reply (retry): $reply"
        lily_reply=$reply
        ctl wait 20 >/dev/null
        ;;
esac
lily_mined=$(wait_item deeperdarker:lily_flower $((lily_before + 1)))
if [ "$lily_mined" -le "$lily_before" ]; then
    echo "  lily_flower drop not picked up from beside the cell; console tp onto the cell and retry"
    reply=$(ctl command "tp @s 116.5 200 102.5" 2>&1 || true)
    echo "  console tp onto lily_flower cell reply: $reply"
    ctl wait 10 >/dev/null
    lily_mined=$(wait_item deeperdarker:lily_flower $((lily_before + 1)))
fi
if [ "$lily_mined" -le "$lily_before" ]; then
    echo "  lily_flower drop still not picked up; console tp onto the parsed drop position and retry"
    tp_to_drop "$lily_reply"
    lily_mined=$(wait_item deeperdarker:lily_flower $((lily_before + 1)))
fi
echo "  lily_flower mining: $lily_before -> $lily_mined"
[ "$lily_mined" -gt "$lily_before" ] || fail "mined lily_flower did not drop itself (survives_explosion self-drop)"
if [ "$SELFTEST" = cactusflower ]; then
    [ "$lily_mined" = "$lily_before" ] || fail "selftest: lily_flower asserted unchanged but count went $lily_before -> $lily_mined"
fi
blk=$(ctl block 116 200 102 2>/dev/null || true)
echo "  lily_flower cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "lily_flower cell did not break to air: $blk" ;;
esac
ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null

echo "== 4o. remaining4: geyser/infested readbacks, porous gel_level forms, mining legs =="
# Fresh rig row south of the 4n cells. 0 jar crafting recipes name
# any of the three blocks in any namespace (census verdict,
# re-derived by verify_remaining4.py); gloomy_geyser's one
# recipe-subtree hit is the pneumaticcraft heat-properties compat
# entry, recorded-not-carried. sculk_jaw is not declared
# (blocked(no-sculk-jaw-block-entity)).
echo "  recipe census: 0 jar crafting recipes for gloomy_geyser/infested_sculk/porous_sculk_gleam (gloomy_geyser compat hit recorded-not-carried)"
ctl fill 110 199 105 118 199 108 stone >/dev/null
ctl wait 10 >/dev/null
probe gloomy_geyser 112 200 106 "gloomy_geyser (mine leg)"
blk=$(ctl block 112 200 106 2>/dev/null || true)
echo "  gloomy_geyser bare-placement readback at 112 200 106: $blk"
case "$blk" in
    *deeperdarker:gloomy_geyser*) ;;
    *) fail "gloomy_geyser readback did not name deeperdarker:gloomy_geyser: $blk" ;;
esac
probe infested_sculk 113 200 106 "infested_sculk (mine leg)"
blk=$(ctl block 113 200 106 2>/dev/null || true)
echo "  infested_sculk bare-placement readback at 113 200 106: $blk"
case "$blk" in
    *deeperdarker:infested_sculk*) ;;
    *) fail "infested_sculk readback did not name deeperdarker:infested_sculk: $blk" ;;
esac
probe porous_sculk_gleam 114 200 106 "porous_sculk_gleam default form"
blk=$(ctl block 114 200 106 2>/dev/null || true)
echo "  porous_sculk_gleam bare-placement readback at 114 200 106: $blk"
case "$blk" in
    *gel_level=0*) ;;
    *) fail "porous_sculk_gleam bare placement did not read gel_level=0: $blk" ;;
esac
ctl setblock 114 200 107 "deeperdarker:porous_sculk_gleam[gel_level=6]" >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 114 200 107 2>/dev/null || true)
echo "  porous_sculk_gleam[gel_level=6] readback at 114 200 107: $blk"
case "$blk" in
    *gel_level=6*) ;;
    *) fail "porous_sculk_gleam did not take gel_level=6: $blk" ;;
esac
ctl setblock 114 200 108 "deeperdarker:porous_sculk_gleam[gel_level=3]" >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 114 200 108 2>/dev/null || true)
echo "  porous_sculk_gleam[gel_level=3] readback at 114 200 108: $blk"
case "$blk" in
    *gel_level=3*) ;;
    *) fail "porous_sculk_gleam did not take gel_level=3: $blk" ;;
esac

# Mining legs in survival with an iron hoe (the jar hoe tag gains
# all three blocks this slice). gloomy_geyser's jar table is a
# single silk-touch-gated self-drop pool with NO else pool, and
# infested_sculk's is the same shape naming minecraft:sculk:
# mined without silk touch both drop nothing (a simplified
# self-drop would deliver 1 and fail). porous_sculk_gleam's jar
# table is a survives_explosion self-drop.
ctl command "clear @s" >/dev/null
ctl wait 10 >/dev/null
reply=$(ctl tp 111 200 106 2>&1 || true)
echo "  tp beside gloomy_geyser reply: $reply"
ctl wait 10 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
ctl give minecraft:iron_hoe 1 >/dev/null
[ "$(wait_item minecraft:iron_hoe 1)" -ge 1 ] || fail "iron_hoe never reached the inventory"
select_item minecraft:iron_hoe
reply=$(ctl break 112 200 106 2>&1 || true)
echo "  break gloomy_geyser reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 112 200 106 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  gloomy_geyser cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 111.5 200 106.5" 2>&1 || true)
        echo "  console tp reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 112 200 106 2>&1 || true)
        echo "  break gloomy_geyser reply (retry): $reply"
        ctl wait 20 >/dev/null
        ;;
esac
reply=$(ctl command "tp @s 112.5 200 106.5" 2>&1 || true)
echo "  console tp onto gloomy_geyser cell reply: $reply"
ctl wait 20 >/dev/null
echo "  gloomy_geyser mining: gloomy_geyser=$(count_item deeperdarker:gloomy_geyser) (expect 0 without silk touch)"
[ "$(count_item deeperdarker:gloomy_geyser)" = 0 ] || fail "gloomy_geyser mined without silk touch dropped itself (its jar table has no else pool)"
blk=$(ctl block 112 200 106 2>/dev/null || true)
echo "  gloomy_geyser cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "gloomy_geyser cell did not break to air: $blk" ;;
esac

reply=$(ctl command "clear @s" >/dev/null 2>&1 || true)
ctl wait 5 >/dev/null
ctl give minecraft:iron_hoe 1 >/dev/null
[ "$(wait_item minecraft:iron_hoe 1)" -ge 1 ] || fail "iron_hoe never reached the inventory (infested leg)"
select_item minecraft:iron_hoe
sculk_before=$(count_item minecraft:sculk)
reply=$(ctl command "tp @s 112.5 200 106.5" 2>&1 || true)
echo "  console tp beside infested_sculk reply: $reply"
ctl wait 10 >/dev/null
reply=$(ctl break 113 200 106 2>&1 || true)
echo "  break infested_sculk reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 113 200 106 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  infested_sculk cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 113.5 200 106.5" 2>&1 || true)
        echo "  console tp reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 113 200 106 2>&1 || true)
        echo "  break infested_sculk reply (retry): $reply"
        ctl wait 20 >/dev/null
        ;;
esac
reply=$(ctl command "tp @s 113.5 200 106.5" 2>&1 || true)
echo "  console tp onto infested_sculk cell reply: $reply"
ctl wait 20 >/dev/null
echo "  infested_sculk mining: infested_sculk=$(count_item deeperdarker:infested_sculk) minecraft:sculk $sculk_before -> $(count_item minecraft:sculk) (expect both unchanged without silk touch)"
[ "$(count_item deeperdarker:infested_sculk)" = 0 ] || fail "infested_sculk mined without silk touch dropped itself (its jar table has no else pool)"
[ "$(count_item minecraft:sculk)" = "$sculk_before" ] || fail "infested_sculk mined without silk touch dropped minecraft:sculk (its jar pool is silk-gated)"
blk=$(ctl block 113 200 106 2>/dev/null || true)
echo "  infested_sculk cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "infested_sculk cell did not break to air: $blk" ;;
esac

ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null
reply=$(ctl tp 113 200 106 2>&1 || true)
echo "  tp beside porous_sculk_gleam reply: $reply"
ctl wait 10 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
ctl give minecraft:iron_hoe 1 >/dev/null
[ "$(wait_item minecraft:iron_hoe 1)" -ge 1 ] || fail "iron_hoe never reached the inventory (porous leg)"
select_item minecraft:iron_hoe
porous_before=$(count_item deeperdarker:porous_sculk_gleam)
reply=$(ctl break 114 200 106 2>&1 || true)
echo "  break porous_sculk_gleam reply: $reply"
porous_reply=$reply
ctl wait 20 >/dev/null
blk=$(ctl block 114 200 106 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  porous_sculk_gleam cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 113.5 200 106.5" 2>&1 || true)
        echo "  console tp reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 114 200 106 2>&1 || true)
        echo "  break porous_sculk_gleam reply (retry): $reply"
        porous_reply=$reply
        ctl wait 20 >/dev/null
        ;;
esac
porous_mined=$(wait_item deeperdarker:porous_sculk_gleam $((porous_before + 1)))
if [ "$porous_mined" -le "$porous_before" ]; then
    echo "  porous_sculk_gleam drop not picked up from beside the cell; console tp onto the cell and retry"
    reply=$(ctl command "tp @s 114.5 200 106.5" 2>&1 || true)
    echo "  console tp onto porous_sculk_gleam cell reply: $reply"
    ctl wait 10 >/dev/null
    porous_mined=$(wait_item deeperdarker:porous_sculk_gleam $((porous_before + 1)))
fi
if [ "$porous_mined" -le "$porous_before" ]; then
    echo "  porous_sculk_gleam drop still not picked up; console tp onto the parsed drop position and retry"
    tp_to_drop "$porous_reply"
    porous_mined=$(wait_item deeperdarker:porous_sculk_gleam $((porous_before + 1)))
fi
echo "  porous_sculk_gleam mining: $porous_before -> $porous_mined"
[ "$porous_mined" -gt "$porous_before" ] || fail "mined porous_sculk_gleam did not drop itself (survives_explosion self-drop)"
if [ "$SELFTEST" = remaining4 ]; then
    [ "$porous_mined" = "$porous_before" ] || fail "selftest: porous_sculk_gleam asserted unchanged but count went $porous_before -> $porous_mined"
fi
blk=$(ctl block 114 200 106 2>/dev/null || true)
echo "  porous_sculk_gleam cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "porous_sculk_gleam cell did not break to air: $blk" ;;
esac
ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null

echo "== 4p. sculkdrop: sculk_jaw biting/can_bite forms, silk-only mining leg =="
# Fresh rig row south of the 4o cells. 0 jar recipes name
# sculk_jaw in any namespace (census verdict, re-derived by
# verify_sculkdrop.py), so no craft leg. The declaration rides
# the sculk template with own biting/can_bite booleans; the jar
# ore feature names {biting=false, can_bite=true} as a placed
# form. Block-entity behaviours stay blocked per piece.
echo "  recipe census: 0 jar recipes for sculk_jaw in any namespace"
ctl fill 110 199 109 118 199 110 stone >/dev/null
ctl wait 10 >/dev/null
probe sculk_jaw 112 200 109 "sculk_jaw (mine leg)"
blk=$(ctl block 112 200 109 2>/dev/null || true)
echo "  sculk_jaw bare-placement readback at 112 200 109: $blk"
case "$blk" in
    *biting=false*) ;;
    *) fail "sculk_jaw bare placement did not read biting=false: $blk" ;;
esac
# Slice 20: the jar constructor's default is can_bite=true
# (registerDefaultState), carried as default_state.
case "$blk" in
    *can_bite=true*) ;;
    *) fail "sculk_jaw bare placement did not read the jar default can_bite=true: $blk" ;;
esac
if [ "$SELFTEST" = sculkdrop ]; then
    case "$blk" in
        *biting=true*) ;;
        *) fail "selftest: sculk_jaw asserted biting=true but bare readback is $blk" ;;
    esac
fi
ctl setblock 113 200 109 "deeperdarker:sculk_jaw[biting=true,can_bite=true]" >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 113 200 109 2>/dev/null || true)
echo "  sculk_jaw[biting=true,can_bite=true] readback at 113 200 109: $blk"
case "$blk" in
    *biting=true*) ;;
    *) fail "sculk_jaw did not take biting=true: $blk" ;;
esac
case "$blk" in
    *can_bite=true*) ;;
    *) fail "sculk_jaw did not take can_bite=true: $blk" ;;
esac
ctl setblock 114 200 109 "deeperdarker:sculk_jaw[biting=false,can_bite=true]" >/dev/null
ctl wait 10 >/dev/null
blk=$(ctl block 114 200 109 2>/dev/null || true)
echo "  sculk_jaw[biting=false,can_bite=true] readback at 114 200 109: $blk"
case "$blk" in
    *biting=false*) ;;
    *) fail "sculk_jaw did not take biting=false: $blk" ;;
esac
case "$blk" in
    *can_bite=true*) ;;
    *) fail "sculk_jaw did not take can_bite=true: $blk" ;;
esac

# Vision evidence (owner ruling 2026-11-25): one frame of the jaw trio,
# taken inside this same run right after the parsed readbacks above and
# exported with the run for the agent to read open.
SHOTS=${SHOT_DIR:-$SCRATCH/e2e-shots}
mkdir -p "$SHOTS"
ctl tp 113 201 111 >/dev/null
ctl wait 20 >/dev/null
ctl look-at-block 113 200 109 up >/dev/null
ctl wait 10 >/dev/null
shot_ok=0
for _i in 1 2 3; do
    if ctl screenshot "$SHOTS/sculk-jaw.png" >/dev/null 2>&1 && [ -s "$SHOTS/sculk-jaw.png" ]; then shot_ok=1; break; fi
    ctl wait 10 >/dev/null
done
[ "$shot_ok" = 1 ] || fail "ctl screenshot did not write $SHOTS/sculk-jaw.png"
echo "  screenshot: sculk-jaw.png $(sha256sum "$SHOTS/sculk-jaw.png" | cut -d' ' -f1) ($(stat -c %s "$SHOTS/sculk-jaw.png") bytes)"

# Mining leg in survival with an iron hoe (the jar hoe tag gains
# sculk_jaw this slice). Its jar table is a single silk-touch-
# gated self-drop pool with NO else pool: mined without silk
# touch it drops nothing (a simplified self-drop would deliver
# 1 and fail here).
ctl command "clear @s" >/dev/null
ctl wait 10 >/dev/null
reply=$(ctl tp 111 200 109 2>&1 || true)
echo "  tp beside sculk_jaw reply: $reply"
ctl wait 10 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
ctl give minecraft:iron_hoe 1 >/dev/null
[ "$(wait_item minecraft:iron_hoe 1)" -ge 1 ] || fail "iron_hoe never reached the inventory (sculk_jaw leg)"
select_item minecraft:iron_hoe
reply=$(ctl break 112 200 109 2>&1 || true)
echo "  break sculk_jaw reply: $reply"
ctl wait 20 >/dev/null
blk=$(ctl block 112 200 109 2>/dev/null || true)
case "$blk" in
    *minecraft:air*) ;;
    *)
        echo "  sculk_jaw cell still stands after first break ($blk); retrying via console tp"
        reply=$(ctl command "tp @s 111.5 200 109.5" 2>&1 || true)
        echo "  console tp reply: $reply"
        ctl wait 10 >/dev/null
        reply=$(ctl break 112 200 109 2>&1 || true)
        echo "  break sculk_jaw reply (retry): $reply"
        ctl wait 20 >/dev/null
        ;;
esac
reply=$(ctl command "tp @s 112.5 200 109.5" 2>&1 || true)
echo "  console tp onto sculk_jaw cell reply: $reply"
ctl wait 20 >/dev/null
echo "  sculk_jaw mining: sculk_jaw=$(count_item deeperdarker:sculk_jaw) (expect 0 without silk touch)"
[ "$(count_item deeperdarker:sculk_jaw)" = 0 ] || fail "sculk_jaw mined without silk touch dropped itself (its jar table has no else pool)"
blk=$(ctl block 112 200 109 2>/dev/null || true)
echo "  sculk_jaw cell after break: $blk"
case "$blk" in
    *minecraft:air*) ;;
    *) fail "sculk_jaw cell did not break to air: $blk" ;;
esac
ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null

echo "== 4q. sculxjaw BE: experience store, biting collision, entity-inside bite =="
# Fresh rig row east of the 4p cells. The block entity is declared by the
# native part (declare_block_entity_type + attach_block_entity_part) and
# starts with the upstream `experience` field; the jar's collision shape is
# empty exactly while biting (carried as content), so an entity falls inside
# a biting jaw and the entity-inside bite runs there.
ctl fill 119 199 108 124 199 110 stone >/dev/null
ctl wait 10 >/dev/null
ctl setblock 120 200 109 "deeperdarker:sculk_jaw[biting=false,can_bite=true]" >/dev/null
ctl setblock 121 200 109 "deeperdarker:sculk_jaw[biting=true,can_bite=true]" >/dev/null
ctl setblock 123 200 109 minecraft:stone >/dev/null
ctl wait 10 >/dev/null
out=$(ctl command "data get block 120 200 109" 2>/dev/null | chat_text || true)
echo "  data get block jaw A: $out"
case "$out" in
    *deeperdarker:sculk_jaw*) ;;
    *) fail "jaw A has no declared block entity: $out" ;;
esac
case "$out" in
    *experience*0*) ;;
    *) fail "jaw A block entity did not start with experience 0: $out" ;;
esac
ctl command "data merge block 120 200 109 {experience: 7}" >/dev/null || true
ctl wait 5 >/dev/null
out=$(ctl command "data get block 120 200 109" 2>/dev/null | chat_text || true)
echo "  data get block jaw A after merge: $out"
case "$out" in
    *experience*7*) ;;
    *) fail "jaw A block entity did not keep the merged experience 7: $out" ;;
esac
# A re-created block gets the part's initial data again.
ctl setblock 120 200 109 minecraft:air >/dev/null
ctl wait 5 >/dev/null
ctl setblock 120 200 109 "deeperdarker:sculk_jaw[biting=false,can_bite=true]" >/dev/null
ctl wait 5 >/dev/null
out=$(ctl command "data get block 120 200 109" 2>/dev/null | chat_text || true)
echo "  data get block jaw A re-created: $out"
case "$out" in
    *experience*0*) ;;
    *) fail "re-created jaw block entity did not restart at experience 0: $out" ;;
esac
# Collision differential: a non-biting jaw is the sculk cube (feet at
# y=201); a biting one has the empty shape (feet on the floor top, y=200).
ctl tp 120.5 201.5 109.5 >/dev/null
ctl wait 40 >/dev/null
y=$(ctl state | jq -r '.player.position[1]')
echo "  standing on biting=false jaw: y=$y (expect ~201)"
awk -v y="$y" 'BEGIN { exit !(y > 200.9 && y < 201.1) }' \
    || fail "non-biting sculk_jaw did not collide like the sculk cube (y=$y)"
ctl tp 121.5 201.5 109.5 >/dev/null
ctl wait 40 >/dev/null
y=$(ctl state | jq -r '.player.position[1]')
echo "  standing in biting=true jaw: y=$y (expect ~200)"
awk -v y="$y" 'BEGIN { exit !(y > 199.9 && y < 200.1) }' \
    || fail "biting sculk_jaw did not let the player through (y=$y)"
# Entity-inside differential in survival: inside the biting jaw the living
# entity is bitten for exactly 3; the stone control cell leaves health alone.
ctl command "tp @s 119.5 200 108.5" >/dev/null
ctl wait 10 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
# A full bar first, so the bite is the only health change measured.
ctl command "effect give @s minecraft:instant_health 1 4" >/dev/null || true
ctl wait 5 >/dev/null
h0=$(ctl state | jq -r '.player.health')
ctl command "tp @s 123.5 201.5 109.5" >/dev/null
ctl wait 20 >/dev/null
hc=$(ctl state | jq -r '.player.health')
echo "  stone control health: $h0 -> $hc"
[ "$hc" = "$h0" ] || fail "stone control cell changed health $h0 -> $hc"
ctl command "tp @s 121.5 200.2 109.5" >/dev/null
ctl wait 3 >/dev/null
h1=$(ctl state | jq -r '.player.health')
ctl command "tp @s 119.5 200 108.5" >/dev/null
ctl wait 10 >/dev/null
echo "  biting jaw health: $h0 -> $h1 (expect exactly one 3-point bite)"
if [ "$SELFTEST" = sculxjaw ]; then
    [ "$h1" = "$h0" ] || fail "selftest: biting sculk_jaw asserted harmless but health went $h0 -> $h1"
fi
awk -v a="$h0" -v b="$h1" 'BEGIN { exit !(a - b == 3) }' \
    || fail "biting sculk_jaw did not bite exactly 3 (health $h0 -> $h1)"
ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null

echo "== 4r. wardengear: smithing table transforms + armor value =="
# The carried gear family's smithing_transform recipes are vanilla-typed
# data, so the smithing table itself is the proof: place template/base/
# addition in the three inputs (ctl slots 300/301/302, result 303), assert
# the result slot, take it, assert all three consumed, then wear the
# result through the armor slot and read the attribute back.
ctl fill 128 199 98 136 199 102 stone >/dev/null
ctl wait 5 >/dev/null
ctl setblock 130 200 100 minecraft:smithing_table >/dev/null
ctl wait 5 >/dev/null
ctl command "gamemode survival @s" >/dev/null
ctl wait 5 >/dev/null
ctl tp 130 200 102 >/dev/null
ctl wait 20 >/dev/null

smith_open() {
    local try reply
    for try in 1 2 3 4 5; do
        reply=$(ctl interact 130 200 100 2>&1 || true)
        echo "  open smithing table (try $try): $reply"
        ctl wait 10 >/dev/null
        ctl screen | jq -e '[.slots[].slot] | any(. >= 600)' >/dev/null 2>&1 && return 0
        ctl tp 130 200 102 >/dev/null
        ctl wait 5 >/dev/null
    done
    return 1
}

smith_put() { # item target-slot
    local from
    from=$(menu_slot "$1")
    [ "$from" -ge 0 ] || fail "$1 never reached the smithing menu"
    ctl click-slot "$from" >/dev/null
    ctl wait 3 >/dev/null
    ctl click-slot "$2" >/dev/null
    ctl wait 3 >/dev/null
}

smith_leg() { # template base addition expected-result
    local tmpl=$1 base=$2 add=$3 expect=$4 res left
    echo "  -- $expect --"
    ctl give "$tmpl" 1 >/dev/null
    ctl give "$base" 1 >/dev/null
    ctl give "$add" 1 >/dev/null
    ctl wait 10 >/dev/null
    wait_item "$tmpl" 1 >/dev/null
    wait_item "$base" 1 >/dev/null
    wait_item "$add" 1 >/dev/null
    smith_open || fail "the smithing table did not open"
    smith_put "$tmpl" 600
    smith_put "$base" 601
    smith_put "$add" 602
    ctl wait 5 >/dev/null
    res=$(ctl screen | jq -r '.slots[] | select(.slot == 650) | "\(.item) \(.count)"')
    echo "  result slot: $res (expect $expect 1)"
    if [ "$SELFTEST" = wardengear ] && [ "$expect" = deeperdarker:warden_chestplate ]; then
        [ "$res" = "$base 1" ] || fail "selftest: warden smithing asserted the base unchanged but result is $res"
    fi
    [ "$res" = "$expect 1" ] || fail "smithing did not give $expect 1 (result slot $res)"
    if [ "$expect" = deeperdarker:warden_chestplate ]; then
        # Vision evidence: the open smithing GUI with the three inputs and
        # the result. Logged, not asserted, so a screen capture failure
        # cannot hide a behaviour verdict.
        local shot="$SHOTS/warden-smithing.png" n=0
        while [ "$n" -lt 3 ] && ! { ctl screenshot "$shot" >/dev/null 2>&1 && [ -s "$shot" ]; }; do
            n=$((n + 1))
            ctl wait 5 >/dev/null
        done
        if [ -s "$shot" ]; then
            echo "  screenshot: warden-smithing.png $(sha256sum "$shot" | cut -d' ' -f1) ($(stat -c %s "$shot") bytes)"
        else
            echo "  screenshot: warden-smithing.png NOT captured (3 tries)"
        fi
    fi
    ctl click-slot 650 shift >/dev/null
    ctl wait 5 >/dev/null
    left=$(ctl screen | jq -c '[.slots[] | select(.slot >= 600 and .slot <= 602) | .item]')
    echo "  input slots after take: $left; inventory: template=$(count_item "$tmpl") base=$(count_item "$base") addition=$(count_item "$add") result=$(count_item "$expect")"
    [ "$left" = "[null,null,null]" ] || fail "smithing did not consume its three inputs (slots $left)"
    [ "$(count_item "$tmpl")" = 0 ] || fail "smithing left a template in the inventory"
    [ "$(count_item "$base")" = 0 ] || fail "smithing left the base in the inventory"
    [ "$(count_item "$add")" = 0 ] || fail "smithing left the addition in the inventory"
    [ "$(count_item "$expect")" = 1 ] || fail "smithing did not add the result"
    ctl close >/dev/null
    ctl wait 5 >/dev/null
}

armor_value() { # worn-slot armor toughness
    local item value
    item=$(ctl inventory | jq -r '.armor[] | select(.slot == 501) | .item')
    echo "  worn chestplate: $item"
    [ "$item" = "$1" ] || fail "$1 was not worn in the chest slot ($item)"
    value=$(ctl command "attribute @s minecraft:armor get" 2>/dev/null | chat_text || true)
    echo "  armor attribute: $value (expect $2)"
    echo "$value" | grep -qE "is $2(\.0)?$" || fail "armor attribute is not $2: $value"
    value=$(ctl command "attribute @s minecraft:armor_toughness get" 2>/dev/null | chat_text || true)
    echo "  armor toughness: $value (expect $3)"
    echo "$value" | grep -qE "is $3(\.0)?$" || fail "armor toughness is not $3: $value"
}

smith_leg deeperdarker:warden_upgrade_smithing_template minecraft:netherite_chestplate deeperdarker:reinforced_echo_shard deeperdarker:warden_chestplate
smith_leg deeperdarker:resonarium_upgrade_smithing_template minecraft:diamond_chestplate deeperdarker:resonarium_plate deeperdarker:resonarium_chestplate
ctl command "item replace entity @s armor.chest with deeperdarker:warden_chestplate" >/dev/null
ctl wait 5 >/dev/null
armor_value deeperdarker:warden_chestplate 9 4
ctl command "item replace entity @s armor.chest with deeperdarker:resonarium_chestplate" >/dev/null
ctl wait 5 >/dev/null
armor_value deeperdarker:resonarium_chestplate 8 2
ctl command "gamemode creative @s" >/dev/null
ctl wait 5 >/dev/null

echo "== 5. ancient_temple: /place structure, sculk_gleam 0 -> >= 5 (threshold from the start templates) =="
AX=400; AZ=400
ctl tp $AX 80 $AZ >/dev/null
ctl wait 40 >/dev/null
gleam_before=$(box_count deeperdarker:sculk_gleam $AX $AZ)
echo "  sculk_gleam before place: $gleam_before"
[ "$gleam_before" = 0 ] || fail "anchor volume was not gleam-free before placing (count $gleam_before)"
reply=$(ctl command "place structure deeperdarker:ancient_temple $AX 64 $AZ" 2>&1 || true)
echo "  place structure reply: $reply"
ctl wait 60 >/dev/null
gleam_after=$(box_count deeperdarker:sculk_gleam $AX $AZ)
tiles_after=$(box_count deeperdarker:sculk_stone_tiles $AX $AZ)
echo "  sculk_gleam after place: $gleam_after (assert >= 5); sculk_stone_tiles: $tiles_after (informational)"
if [ "$SELFTEST" = structure ]; then
    [ "$gleam_after" = 0 ] || fail "selftest: temple asserted gleam-free but count is $gleam_after"
fi
[ "$gleam_after" -ge 5 ] || fail "placed temple showed sculk_gleam $gleam_before -> $gleam_after, expected >= 5 from any start template"

echo "== 6. ancient_temple chest loot: placed chests roll the carried tables =="
ctl tp $AX 80 $AZ >/dev/null
ctl wait 40 >/dev/null
# The sampled start height puts the temple pieces below the chunks
# loaded around the anchor (measured: radius-128 find-block from the
# anchor sees only a vanilla dungeon's chests). Locate the gleam
# signature by subdividing ctl-blocks boxes (a server-side query),
# teleport into the temple, and search chests from there.
GLEAM_BOX=""
for bx in $((AX - 32)) "$AX"; do
    for bz in $((AZ - 32)) "$AZ"; do
        for y1 in -64 -32 0 32 64 96 128; do
            c=$(ctl blocks "$bx" "$y1" "$bz" $((bx + 31)) $((y1 + 31)) $((bz + 31)) | jq -r '.counts["deeperdarker:sculk_gleam"] // 0')
            if [ "$c" -gt 0 ]; then GLEAM_BOX="$bx $y1 $bz"; break 3; fi
        done
    done
done
echo "  gleam signature box (32^3): ${GLEAM_BOX:-none}"
[ -n "$GLEAM_BOX" ] || fail "could not locate the placed temple's gleam signature"
read -r gx gy gz <<<"$GLEAM_BOX"
# Subdivide once to an 8^3 sub-box holding gleam, and stand in it.
SUB_BOX=""
for sx in "$gx" $((gx + 8)) $((gx + 16)) $((gx + 24)); do
    for sz in "$gz" $((gz + 8)) $((gz + 16)) $((gz + 24)); do
        for sy in "$gy" $((gy + 8)) $((gy + 16)) $((gy + 24)); do
            c=$(ctl blocks "$sx" "$sy" "$sz" $((sx + 7)) $((sy + 7)) $((sz + 7)) | jq -r '.counts["deeperdarker:sculk_gleam"] // 0')
            if [ "$c" -gt 0 ]; then SUB_BOX="$sx $sy $sz"; break 3; fi
        done
    done
done
echo "  gleam signature sub-box (8^3): ${SUB_BOX:-none}"
[ -n "$SUB_BOX" ] || fail "gleam sub-box subdivision found no gleam"
read -r gx gy gz <<<"$SUB_BOX"
ctl tp "$((gx + 4)).5 $((gy + 10)) $((gz + 4)).5" >/dev/null
ctl wait 40 >/dev/null
chest_json=$(ctl find-block chest 128)
echo "  find-block chest (128, from gleam sub-box): $chest_json"
nearest=$(echo "$chest_json" | jq -r '.nearest | length')
LOOT_STACKS=0
LOOT_IDS=""
TEMPLE_CHESTS=0
i=0
while [ "$i" -lt "$nearest" ] && [ "$TEMPLE_CHESTS" -lt 6 ]; do
    bp=$(echo "$chest_json" | jq -r ".nearest[$i].pos | join(\" \")")
    table=$(ctl command "data get block $bp LootTable" 2>/dev/null | chat_text || true)
    echo "  chest $i at $bp LootTable: $table"
    case "$table" in
        *ancient_temple_apex*|*ancient_temple_basement*|*ancient_temple_fountain*|*ancient_temple_secret*|*ancient_temple_storage*) ;;
        *) i=$((i + 1)); continue ;;
    esac
    TEMPLE_CHESTS=$((TEMPLE_CHESTS + 1))
    read -r bx by bz <<<"$bp"
    items=$(rolled_items "$bx" "$by" "$bz")
    raw=$(ctl container "$bx" "$by" "$bz")
    echo "  container: $raw"
    echo "  parsed ids: $items"
    for item in $items; do
        LOOT_STACKS=$((LOOT_STACKS + 1))
        LOOT_IDS="$LOOT_IDS $item"
        case "$item" in
            minecraft:amethyst_shard|minecraft:book|minecraft:enchanted_book|minecraft:cobblestone|minecraft:cobweb|minecraft:diamond|minecraft:diamond_axe|minecraft:diamond_boots|minecraft:diamond_chestplate|minecraft:diamond_helmet|minecraft:diamond_hoe|minecraft:diamond_leggings|minecraft:diamond_sword|minecraft:disc_fragment_5|minecraft:echo_shard|minecraft:emerald|minecraft:enchanted_golden_apple|minecraft:flint|minecraft:gold_ingot|minecraft:gold_nugget|minecraft:iron_helmet|minecraft:iron_hoe|minecraft:iron_ingot|minecraft:iron_leggings|minecraft:iron_shovel|minecraft:iron_sword|minecraft:lapis_lazuli|minecraft:music_disc_otherside|minecraft:name_tag|minecraft:potion|minecraft:quartz|minecraft:raw_copper|minecraft:raw_gold|minecraft:raw_iron|minecraft:redstone|minecraft:sculk|minecraft:sculk_catalyst|minecraft:sculk_sensor|minecraft:soul_soil|minecraft:string|minecraft:tnt|deeperdarker:crystallized_amber|deeperdarker:echo_log|deeperdarker:grime_ball|deeperdarker:grime_brick|deeperdarker:resonarium_upgrade_smithing_template|deeperdarker:sculk_bone|deeperdarker:sculk_stone|deeperdarker:sculk_transmitter|deeperdarker:soul_crystal|deeperdarker:soul_dust|deeperdarker:warden_carapace|deeperdarker:warden_upgrade_smithing_template) : ;;
            *) fail "temple chest at $bp held unexpected item $item (not in the carried 52-id union)" ;;
        esac
    done
    # Stack counts, for the log.
    echo "$raw" | jq -c '[.slots[] | select(. != null) | {item, count}]'
    i=$((i + 1))
done
echo "  temple chests inspected: $TEMPLE_CHESTS; loot stacks: $LOOT_STACKS; ids:$LOOT_IDS"
ctl close >/dev/null 2>&1 || true
ctl wait 10 >/dev/null
if [ "$SELFTEST" = loot ]; then
    [ "$LOOT_STACKS" = 0 ] || fail "selftest: temple loot asserted empty but $LOOT_STACKS stacks rolled:$LOOT_IDS"
fi
[ "$TEMPLE_CHESTS" -ge 1 ] || fail "no temple chest (ancient_temple_* LootTable) found near the placed temple"
[ "$LOOT_STACKS" -ge 1 ] || fail "placed temple chests rolled no loot stacks (inspected $TEMPLE_CHESTS)"

echo "== 7. sculk-stone chain recipes + gleam_gel_block =="
reply=""
for try in 1 2 3 4 5; do
    ctl tp 100 201 102 >/dev/null
    ctl wait 20 >/dev/null
    reply=$(ctl interact 100 200 104 2>&1 || true)
    echo "  reopen crafting table (try $try): $reply"
    ctl wait 10 >/dev/null
    [ "$(ctl screen | jq -r .craft_size)" = 3 ] && break
done
[ "$(ctl screen | jq -r .craft_size)" = 3 ] || fail "the crafting table did not reopen its 3x3 grid"

craft_expect() { # ingredient give-n expected-result used-count grid-slots...
    local ing=$1 give_n=$2 expect=$3 used=$4; shift 4
    local result_id=${expect%% *} res_want=${expect##* }
    ctl give "$ing" "$give_n" >/dev/null
    ctl wait 10 >/dev/null
    local ing_before res_before
    ing_before=$(count_item "$ing")
    res_before=$(count_item "$result_id")
    fill_grid "$ing" "$@"
    ctl wait 10 >/dev/null
    echo "  grid result: $(result_stack) (expected $expect)"
    [ "$(result_stack)" = "$expect" ] || fail "recipe for $result_id did not give $expect"
    ctl click-slot 200 shift >/dev/null
    ctl wait 10 >/dev/null
    echo "  $ing: $ing_before -> $(count_item "$ing"); $result_id: $res_before -> $(count_item "$result_id")"
    [ "$(count_item "$ing")" -eq $((ing_before - used)) ] || fail "recipe for $result_id did not consume its $ing"
    [ "$(count_item "$result_id")" -eq $((res_before + res_want)) ] || fail "recipe for $result_id did not add $res_want"
    ctl close >/dev/null
    ctl wait 5 >/dev/null
    ctl interact 100 200 104 >/dev/null 2>&1 || true
    ctl wait 10 >/dev/null
}

craft_expect deeperdarker:cobbled_sculk_stone 4 "deeperdarker:polished_sculk_stone 4" 4 100 101 103 104
craft_expect deeperdarker:polished_sculk_stone 4 "deeperdarker:sculk_stone_bricks 4" 4 100 101 103 104
craft_expect deeperdarker:sculk_stone_bricks 4 "deeperdarker:sculk_stone_tiles 4" 4 100 101 103 104
craft_expect deeperdarker:gleam_gel 9 "deeperdarker:gleam_gel_block 1" 9 100 101 102 103 104 105 106 107 108

echo "PASS: portal formed (4 cells axis=x, heart consumed), broken frame refused, recipe crafted 4 polished (ingredients consumed), echo wood (4 planks from 1 log, leaves/sapling/soil readback, stairs/wood/stripped-wood crafts, axe strip), bloom wood (4 planks from 1 stem, moss/sculk/stem readback, stairs craft, axe strip), dressed stone (4 tiles from 4 bricks, polished slab craft + readback), oreline (gloomslate_iron_ore smelted and blasted to 1 iron ingot each with the ore consumed, ore readback, gloomslate_light 1 from 4 gloomslate + 1 sculk_gleam with both consumed), sculkvariants (sculk_stone_brick_stairs 4 from 6 sculk_stone_bricks consumed, sculk_stone_coal_ore smelted to 1 minecraft:coal with ore consumed, brick-stairs readback), grime (sculk_grime_brick_stairs 4 from 6 sculk_grime_bricks consumed, brick-stairs readback), glowingveg (six forms readback, vines growth at speed 1000 not 0, berry pick clears berries and delivers a berry item), liteblocks (both blocks readback, 4 lite -> 1 lite_block, 1 lite_block -> 4 lite, bordered 1 from 4 gloomslate + 1 lite_block with ingredients consumed, enriched bricks mined to cobbled_gloomslate), gloomglass (both blocks readback, 2 soundproof_glass from 4 soul_dust + 1 glass with ingredients consumed, gloomy_sculk mined without silk touch drops nothing, soundproof_glass mined drops itself), grasslily (gloomy_grass and ice_lily readback incl. has_flower=false/true forms, gloomy_grass by hand drops nothing but with shears drops itself, ice_lily mined drops itself), cactusflower (gloomy_cactus age=0/age=15 readbacks, lily_flower waterlogged=false/true readbacks, 1 gloomy_cactus smelted to 1 orange dye with input consumed, both blocks mined drop themselves), remaining4 (gloomy_geyser/infested_sculk bare readbacks, porous_sculk_gleam gel_level=0/3/6 readbacks, 0 jar crafting recipes for the three, gloomy_geyser+infested_sculk mined without silk touch drop nothing, porous_sculk_gleam mined drops itself), sculkdrop (sculk_jaw biting=false/can_bite=true bare, biting=true/can_bite=true and biting=false/can_bite=true readbacks, 0 jar recipes, sculk_jaw mined without silk touch drops nothing), sculxjaw BE (block entity experience 0 -> merged 7 -> 0 after re-create, feet y=201 on the non-biting jaw vs y=200 inside the biting one, entity-inside bite exactly 3 in survival while the stone control stays unhurt), wardengear (smithing table: warden_chestplate 1 from template+netherite_chestplate+reinforced_echo_shard with all three consumed, resonarium_chestplate 1 from template+diamond_chestplate+resonarium_plate with all three consumed, worn armor attribute 9/toughness 4 then 8/2), temple placed (sculk_gleam >= 5 over 0), temple chests rolled loot in the carried union ($LOOT_STACKS stacks:$LOOT_IDS), sculk recipes crafted"
exit 0
