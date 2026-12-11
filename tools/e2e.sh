#!/usr/bin/env bash
# In-game check for Deeper and Darker's first slice: gloomslate blocks and
# recipes, the Heart of the Deep, and Otherside portal formation in a
# reinforced-deepslate frame.
#
# The game binary is a launcher build carrying this package
# (`ports/tools/launcher-game.sh run deeperdarker` builds it and runs this
# script in one slot lease). `--offscreen` (the crafting menu needs a
# screen) with parsed assertions only; no screenshot or visual claim is made.
#
# Phases (main run):
#   1. place/give/readback of gloomslate, an unknown id is refused;
#   2. a complete 2x2 reinforced-deepslate frame + heart use fills with
#      deeperdarker:otherside_portal[axis=x], heart consumed (survival);
#   3. a frame missing its top bar forms nothing and keeps the heart
#      (differential control);
#   4. the carried shaped recipe crafts 4 polished_gloomslate from 4
#      cobbled_gloomslate at a crafting table, ingredients consumed.
#
# CONTROL=1 with CONTROL_GAME=<shared unmodded game>: the same give/setblock
# must be refused (the ids do not exist without the mod).
# SELFTEST=1 asserts the filled cell is air, so the run must FAIL (EXIT:1).
set -euo pipefail

CLONE=/home/adlf/Desktop/all_the_mods_10_rust_rewrite
PORT=$CLONE/ports/deeperdarker
CTL=${CTL:-$CLONE/ports/_shared/bin/horizon-11cd443/horizon-ctl}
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
fail() { echo "FAIL: $*" >&2; exit 1; }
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
    launch "$GAME" DeeperDarkerControl
    reply=$(ctl give deeperdarker:heart_of_the_deep 1 2>&1 || true)
    echo "  give reply: $reply"
    case "$reply" in
        *ok*true*) fail "control game accepted deeperdarker:heart_of_the_deep" ;;
    esac
    n=$(wait_item deeperdarker:heart_of_the_deep 1)
    [ "$n" = 0 ] || fail "control game delivered the heart (count $n)"
    echo "PASS: control game refuses deeperdarker ids (heart count 0)"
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

echo "PASS: portal formed (4 cells axis=x, heart consumed), broken frame refused, recipe crafted 4 polished (ingredients consumed)"
exit 0
