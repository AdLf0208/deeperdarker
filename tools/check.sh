#!/usr/bin/env bash
# The SDK ladder for this port, inside one build-slot lease (slice 2):
#
#   BUILD_LOCAL=1 ports/tools/build-slot.sh run --job slice-deeperdarker \
#       --port ports/deeperdarker --step build -- bash ports/deeperdarker/tools/check.sh
#
# BUILD_LOCAL=1 is scoped to this ladder's unit/package/check/fits steps:
# the remote runner's synced copy lacks `.horizon/sdk` (slice-1 finding).
# The game legs run through launcher-game + slot lease with it unset.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

export PATH="/home/adlf/Desktop/all_the_mods_10_rust_rewrite/ports/_shared/bin/horizon-7ec3f5b:$PATH"
export HORIZON_SDK_BASE="${HORIZON_SDK_BASE:-/home/adlf/Desktop/all_the_mods_10_rust_rewrite/ports/_shared/sdk/7ec3f5b/channel}"
export TMPDIR="${TMPDIR:-$PWD/target/tmp}"
mkdir -p "$TMPDIR"

status=0
step() {
    echo "== $*"
    "$@" || status=1
}

step env CARGO_INCREMENTAL=0 cargo test --offline
step env CARGO_INCREMENTAL=0 cargo clippy --offline --all-targets -- -D warnings
step env CARGO_INCREMENTAL=0 cargo fmt --check
step python3 tools/carry_temple.py --check
step python3 tools/carry_loot.py --check
step python3 tools/carry_echo.py --check
step python3 tools/carry_bloom.py --check
step python3 tools/carry_dressed.py --check
step python3 tools/carry_oreline.py --check
step python3 tools/carry_sculkvariants.py --check
step python3 tools/carry_grime.py --check
step python3 tools/carry_glowingveg.py --check
step python3 tools/carry_liteblocks.py --check
step python3 tools/carry_gloomglass.py --check
step python3 tools/carry_grasslily.py --check
step python3 tools/carry_cactusflower.py --check
step python3 tools/carry_remaining4.py --check
step python3 tools/carry_sculkdrop.py --check
step python3 tools/carry_wardengear.py --check
step python3 tools/gen_assets.py --check
step python3 tools/verify_temple.py
step python3 tools/verify_loot.py
step python3 tools/verify_echo.py
step python3 tools/verify_bloom.py
step python3 tools/verify_dressed.py
step python3 tools/verify_oreline.py
step python3 tools/verify_sculkvariants.py
step python3 tools/verify_grime.py
step python3 tools/verify_glowingveg.py
step python3 tools/verify_liteblocks.py
step python3 tools/verify_gloomglass.py
step python3 tools/verify_grasslily.py
step python3 tools/verify_cactusflower.py
step python3 tools/verify_remaining4.py
step python3 tools/verify_sculkdrop.py
step python3 tools/verify_wardengear.py

# `cargo test` writes a root Cargo.lock, and the packer would ship it.
rm -f Cargo.lock
step env CARGO_INCREMENTAL=0 cargo horizon-mod build
cp target/horizon-mod/deeperdarker.hmod ./deeperdarker.hmod || status=1
step sha256sum deeperdarker.hmod

step cargo horizon-mod check deeperdarker.hmod
step cargo horizon-mod fits deeperdarker.hmod --build 7ec3f5b46c2cd06bff377e8080bffef3e7edff19

rm -f Cargo.lock
step env CARGO_INCREMENTAL=0 cargo horizon-mod build
if cmp -s target/horizon-mod/deeperdarker.hmod ./deeperdarker.hmod; then
    echo "== rebuild byte-identical"
else
    echo "== REBUILD DIFFERS"
    status=1
fi

echo "== package"
stat -c '%s bytes  %n' deeperdarker.hmod || status=1
sha256sum deeperdarker.hmod || status=1
python3 -c 'import sys,zipfile; print(f"{len(zipfile.ZipFile(sys.argv[1]).namelist())} entries")' deeperdarker.hmod || status=1
echo "CHECK_EXIT:$status"
exit $status
