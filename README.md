# deeperdarker — Deeper and Darker for Horizon

A Horizon port of Deeper and Darker 1.4.1 (NeoForge 1.21.1, KyaniteMods/DeeperAndDarker),
GPL-3.0 (see `LICENSE`/`LICENSE-NOTICE.md`).

- **Package:** `deeperdarker.hmod` 0.1.18, `api = "0.2"`, game 26.3.
- **Pin:** Horizon `7ec3f5b46c2cd06bff377e8080bffef3e7edff19` + horizon-mixins
  `e59da9094f0c2fdda6c627fe9eff22dec6a906f0` (`horizon-mod.toml` `[native]`).
- **Shape:** content (`deep` tier) plus one native rule: using the Heart of the Deep on a
  reinforced-deepslate frame fills it with `otherside_portal`, and an axe strips the
  carried wood stems to their stripped forms. Everything else is carried content:
  149/149 jar blockstates, the temple structure data route, the temple chest loot tables,
  the warden/resonarium gear family (24 items with their smithing and crafting recipes,
  equipment assets and tags), the jar's carried recipes/tags/loot.

## Layout

```text
horizon-mod.toml        the manifest (id/name/version/api/capabilities + [native] pin)
Cargo.toml              runtime crate; depends on horizon-mod-api from .horizon/sdk/
src/runtime.rs          the port's pure logic (portal geometry, strip mapping, censuses)
src/lib.rs              the one #[mod_api::horizon_mod] impl Hooks
assets/ data/           carried content in the 26.3 pack formats
tools/                  carry_*.py (jar -> 26.3 transforms), verify_*.py (independent
                        re-derivations), gen_assets.py (generated art), e2e.sh (in-game
                        harness), check.sh (local ladder entry)
notes.md                the slice ledger: coverage table, blocked symbols, evidence
```

`.horizon/sdk/` is fetched per clone and gitignored; it is never shipped.

## Testing

`tools/e2e.sh` is the in-game harness (main leg, `CONTROL=1` unmodded differential,
`SELFTEST=<family>` inverted counterfactuals). The hosted pipeline
(`ports/tools/gh-slice.sh` on `test/github-actions-deeperdarker`) runs the ladder, the
package duty and the full e2e; `notes.md` records each slice's evidence.

## Gate status

The Otherside dimension is **not shipped**: cross-level Passage travel is refused
`PassageCrossRefusal::FarLevel` at this pin (re-measured in slice 19). Feature-type
registration is present at 7ec3f5b, but the jar's custom feature semantics are
derivation-absent. See `notes.md`'s coverage table and slice sections.
