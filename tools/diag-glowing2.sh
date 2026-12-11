#!/usr/bin/env bash
# Diag 2: berries=true property setblock + pick, growth differential.
GAME=/home/adlf/.cache/horizon-e2e/11cd443/deeperdarker/horizon-client
CTL=/home/adlf/.cache/horizon-e2e/11cd443/deeperdarker/horizon-ctl
RES=/home/adlf/.cache/horizon-e2e/root/data/horizon-launcher/versions/nightly-2026-12-06-11cd443/.local/horizon-client/26.3
SOCK=/tmp/opencode/deeperdarker-diag2.sock
SCRATCH=$(mktemp -d /tmp/opencode/deeperdarker-diag2-home.XXXXXX)
export HORIZON_HOME=$SCRATCH/game HORIZON_LAUNCHER_HOME=$SCRATCH/launcher
export XDG_DATA_HOME=$SCRATCH/data XDG_CONFIG_HOME=$SCRATCH/config HORIZON_NO_AUDIO=1
cd "$SCRATCH" || exit 9
ctl() { "$CTL" --socket "$SOCK" "$@"; }
cleanup() { ctl quit >/dev/null 2>&1 || true; sleep 1; rm -rf "$SCRATCH"; echo "DIAG2_EXIT:$1"; }
rm -f "$SOCK"
ctl launch --game "$GAME" --world DiagWorld2 --seed 20261105 --creative --offscreen --wait --game-dir "$SCRATCH/game" --resources "$RES" >/dev/null; echo "launch rc=$?"
ctl wait-ready 180 >/dev/null; echo "ready rc=$?"
ctl command "time set 6000" >/dev/null
ctl tp 100 201 102 >/dev/null; ctl wait 40 >/dev/null
ctl fill 98 199 98 112 199 104 stone >/dev/null; echo "fill rc=$?"
ctl tp 100 201 102 >/dev/null; ctl wait 20 >/dev/null
echo "== berries=true plant + pick"
ctl setblock 110 202 100 minecraft:stone >/dev/null
ctl setblock 110 201 100 deeperdarker:glowing_vines; echo "head rc=$?"
ctl setblock 110 200 100 "deeperdarker:glowing_vines_plant[berries=true]"; echo "plant[berries=true] rc=$?"
ctl wait 10 >/dev/null
ctl block 110 200 100; echo "readback rc=$?"
ctl block 110 201 100
echo "inventory before pick:"
ctl inventory | head -c 400; echo
for dx_dy_dz in "1 0 0" "-1 0 0" "0 0 1" "0 0 -1"; do
    read -r dx dy dz <<<"$dx_dy_dz"
    ctl tp "$((110 + dx)).5 200 $((100 + dz)).5" >/dev/null
    ctl wait 10 >/dev/null
    echo "-- interact attempt offset $dx $dz:"
    ctl interact 110 200 100; echo "interact rc=$?"
    ctl wait 10 >/dev/null
    ctl block 110 200 100
done
echo "inventory after pick:"
ctl inventory | head -c 600; echo
echo "== growth differential"
ctl setblock 112 204 100 minecraft:stone >/dev/null
ctl setblock 112 203 100 deeperdarker:glowing_vines; echo "growth head rc=$?"
ctl command "gamerule random_tick_speed 0"; echo "speed0 rc=$?"
ctl wait 60 >/dev/null
echo "speed0 below(202):"; ctl block 112 202 100
echo "speed0 head(203):"; ctl block 112 203 100
ctl command "gamerule random_tick_speed 1000"; echo "speed1000 rc=$?"
grown=0
for try in $(seq 1 40); do
    ctl wait 20 >/dev/null
    below=$(ctl block 112 202 100 2>/dev/null || true)
    echo "try $try below: $below"
    case "$below" in *deeperdarker:glowing_vines*) grown=1; break ;; esac
done
echo "grown=$grown"
ctl command "gamerule random_tick_speed 3" >/dev/null
ctl wait 10 >/dev/null
echo "final below(202):"; ctl block 112 202 100
echo "final above(203):"; ctl block 112 203 100
cleanup 0
