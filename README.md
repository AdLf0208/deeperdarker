# The native-mod structure from 2026-11-18 (SDK layout)

This is a **scaffold copy**, made by the new tool (`cargo horizon-mod new probe --template native`)
from `horizon-rust/horizon@main`, and it is what every port migrates to after the mod-API merge
that retired `.hnmod`.

```text
<mod>.hmod                      # one flat package: content, code, or both
  horizon-mod.toml              # the only manifest; id/name/version/api/capabilities + [native]
  Cargo.toml                    # depends on horizon-mod-api from .horizon/sdk/ (fetched, never shipped)
  Cargo.lock                    # registry dependency pins, when any
  src/lib.rs                    # the one #[mod_api::horizon_mod] impl Hooks
  src/runtime.rs                # the port's pure logic (this campaign's rule), no mod_api types
  assets/<id>/  data/<id>/      # carried content
  icon.png                      # optional, square, <=512x512, <=256 KiB
```

**Removed by the merge** (do not recreate them): `mixins/<id>/`, the per-hook `.rs` helpers,
`horizon-mixin.toml`, `horizon-native.json`, the plan/injection schema, `native/` or `rust/`
folders, `rust-toolchain.toml`.

**Not in this folder on purpose:** `.horizon/sdk/` (fetched per clone, gitignored) and any
`icon.png`. Both are produced locally.

**Blocked today (2026-11-18):** the `nightly` release is still `9f42064` (2026-11-13), which has
no `sdk.json`, so `cargo horizon-mod new --template native` cannot fetch the SDK and the build
cannot start. `ports/tools/watch-nightly.py` watches for the first nightly that ships it and
writes `NIGHTLY-READY.md`.
