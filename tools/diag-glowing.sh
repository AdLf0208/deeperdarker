#!/usr/bin/env bash
# Diagnostic for slice-10 section 4j silent EXIT:1 (predecessor logs).
# Echoes every ctl reply + rc; deliberately no set -e, no discarded stdout.
GAME=/home/adlf/.cache/horizon-e2e/11cd443/deeperdarker/horizon-client
CTL=/home/adlf/.cache/horizon-e2e/11cd443/deeperdarker/horizon-ctl
RES=/home/adlf/.cache/horizon-e2e/root/data/horizon-launcher/versions/nightly-2026-12-06-11cd443/.local/horizon-client/26.3
SOCK=/tmp/opencode/deeperdarker-diag.sock
SCRATCH=$(mktemp -d /tmp/opencode/deeperdarker-diag-home.XXXXXX)
export HORIZON_HOME=$SCRATCH/game HORIZON_LAUNCHER_HOME=$SCRATCH/launcher
export XDG_DATA_HOME=$SCRATCH/data XDG_CONFIG_HOME=$SCRATCH/config HORIZON_NO_AUDIO=1
cd "$SCRATCH" || exit 9
ctl() { "$CTL" --socket "$SOCK" "$@"; }
cleanup() { ctl quit >/dev/null 2>&1 || true; sleep 1; rm -rf "$SCRATCH"; echo "DIAG_EXIT:$1"; }
rm -f "$SOCK"
echo "== launch"
ctl launch --game "$GAME" --world DiagWorld --seed 20261105 --creative --offscreen --wait --game-dir "$SCRATCH/game" --resources "$RES"; echo "launch rc=$?"
ctl wait-ready 180; echo "wait-ready rc=$?"
ctl command "time set 6000"; echo "time rc=$?"
ctl tp 100 201 102; echo "tp rc=$?"
ctl wait 40 >/dev/null; echo "wait rc=$?"
echo "== fill platform (exact e2e 4j args)"
ctl fill 105 199 98 112 199 104 stone; echo "fill rc=$?"
ctl wait 10 >/dev/null; echo "wait rc=$?"
probe() {
    echo "-- probe $1 at $2 $3 $4"
    ctl setblock "$2" "$3" "$4" "$1"; echo "setblock rc=$?"
    ctl wait 10 >/dev/null; echo "wait rc=$?"
    ctl block "$2" "$3" "$4"; echo "block rc=$?"
}
probe deeperdarker:glowing_flowers 105 200 100
ctl setblock 106 201 100 minecraft:stone; echo "stone106 rc=$?"
probe deeperdarker:glowing_grass 106 200 100
ctl setblock 107 201 100 minecraft:stone; echo "stone107 rc=$?"
probe deeperdarker:glowing_roots 107 200 100
ctl setblock 108 202 100 minecraft:stone; echo "stone108 rc=$?"
probe deeperdarker:glowing_roots 108 201 100
probe deeperdarker:glowing_roots_plant 108 200 100
ctl setblock 109 201 100 minecraft:stone; echo "stone109 rc=$?"
probe deeperdarker:glowing_vines 109 200 100
ctl setblock 110 202 100 minecraft:stone; echo "stone110 rc=$?"
probe deeperdarker:glowing_vines 110 201 100
probe deeperdarker:glowing_vines_plant 110 200 100
echo "== state/inventory sanity"
ctl state; echo "state rc=$?"
ctl give deeperdarker:bloom_berries 1; echo "give berries rc=$?"
cleanup 0
