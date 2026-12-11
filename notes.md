# deeperdarker — Deeper and Darker for Horizon

Slice 1 (first port): scaffolded `ports/deeperdarker` at pin `11cd443`, carrying the gloomslate stone line, the Heart of the Deep key item, and Otherside portal formation (native rule). Everything else is classified below.

| | |
|---|---|
| mod | Deeper and Darker 1.4.1 (NeoForge 1.21.1), KyaniteMods/DeeperAndDarker |
| class · tier | `content` · `deep` (ledger row; this slice is the overworld-reachable data+logic cut) |
| licence | **GPL-3.0 rank 1 (copyleft, publishable under GPL-3.0 with source)** — see gate below |
| pin | Horizon `11cd4438f756aa5ed1fb90802dfde0cf7a9e38be` + mixins `e59da9094f0c2fdda6c627fe9eff22dec6a906f0`, game 26.3, `api = "0.2"`, version `0.1.0` |
| package | `deeperdarker.hmod` — 36,672 B, SHA-256 `8cb9752f7b147fb7465060827001d691385788ea3b563193998d6d4dd2d66a72` (built twice byte-identical at the recipe-string fix; check+fits green on these bytes) |
| publishable | yes, in principle (GPL-3.0, source travels; maintainer approval still required) — not published by this slice |

## Skills:
superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices

## Licence gate (Step 1, load-bearing)

- Jar `ports/_shared/licence-cache/deeperdarker-neoforge-1.21.1-1.4.1.jar`,
  `META-INF/neoforge.mods.toml`: `license="GPL-3.0"`. Dependencies declared:
  minecraft + neoforge only (no geckolib — see classification).
- Upstream cloned shallow to `ports/_shared/upstream/deeperdarker/`, checked out
  tag **`v1.4.1`** = commit `f7ba235d078411a1165a8cac184adfe0ccc8cebe`:
  root `LICENSE` is the GPL v3 text (Copyright (C) 2022–2026 Kyanite Mods);
  `gradle.properties` declares `mod_license=GPL-3.0`, `mod_version=1.4.1`.
  A full-tree search found **no second licence file** (no asset licence, no
  ARR/NC/ND rider): one licence covers code and assets at this tag.
- Conflicts resolved: Modrinth (`fnAffV0n`) declares AGPL-3.0-only and the
  ledger row says AGPL-3.0-only; both are stale against the jar + tag and
  the jar/tag win (ledger correction recorded here; `ports/ledger.csv` was
  not edited by this slice — read-only per brief). The repository HEAD
  (Fabric 1.20 branch) later switched its `LICENSE` to AGPL, which is not
  the jar's tag and not this port's source.
- Verdict: code **GPL-3.0, rank 1** — not ARR/NC/ND, so the slice proceeds.
  Assets are under the same single licence (not `assets-arr`); this slice
  nevertheless generates its own textures/models (`tools/gen_assets.py`,
  `--check` green): **0 jar-derived asset bytes**.
- Clone deleted after recording (per brief + AGENTS upstream rules); the
  jar remains in `licence-cache/` as evidence.

## Jar inventory (measured on the 1.4.1 jar; 2,900 entries)

| family | count / ids |
|---|---|
| blocks (blockstates) | 149 (`assets/deeperdarker/blockstates/*.json`) |
| item models (1.21.1 `models/item/`) | 348 |
| recipes (`data/deeperdarker/recipe/`) | 685 entries incl. Create/Mekanism/PneumaticCraft/Farmer's Delight compatibility subtrees |
| loot tables (blocks) | 164 |
| lang keys (`en_us.json`) | 369 |
| structure NBT templates | 79 (ancient_temple 44, gloomaze 16, vanilla ancient-city overrides) |
| worldgen structures | 1 definition (`ancient_temple`, type `minecraft:jigsaw`) + 1 structure set |
| worldgen features/biomes | 4 biomes, ~60 configured features, ~45 placed features, 1 processor list |
| dimension | `data/deeperdarker/dimension/otherside.json` (generator `minecraft:noise` over custom multi-noise biomes) + `dimension_type/otherside.json` |
| portal | `otherside_portal` block (axis property), no frame block of its own — frame is vanilla `minecraft:reinforced_deepslate`; activation item `heart_of_the_deep` (`WardenHeartItem.useOn`) |
| entities (Java-registered types) | 13: boat, chest_boat, angler_fish, anger_pot, fear_pot, sorrow_pot, sculk_centipede, sculk_leech, sculk_snapper, shattered, shriek_worm, sludge, stalker |
| entity animation | vanilla `AnimationDefinition` keyframe classes (8 files under `content/entities/animations/`); **no GeckoLib**: no `software.bernie.geckolib` import anywhere in `src/main/java`, no geckolib in `build.gradle`, no geckolib dependency in the jar's mods.toml. `dependencies.csv`'s `geckolib required` row is stale for this jar/tag. |
| block entities | crystallized amber, doodad signs, gloomslate pot, sculk jaw, sculk transmitter (16 colours), gloomy geyser renderer etc. (classes under `content/blocks/entity/`) |
| warden gear | warden armor set + tools (smithing templates `warden_upgrade_smithing_template`), soul elytra, sonorous staff, sculk transmitter items |
| sounds/textures | entity/item/block sounds and textures throughout |

## Pin surface greps (logged with the commands run)

- GeckoLib/geo: `surface.json` at `11cd443` — `gecko` 0 hits, `GeoModel` 0 hits.
  Not needed at this jar tag (see above); recorded `blocked(no-geckolib-surface|GeoModel)` only if a later slice needs animated geo models.
- Dimension: `DimensionsRegistrar::{add_dimension, add_chunk_generator, add_biome_source, add_density_function_type}` and `Registrar::register_dimension` / `register_chunk_generator` **exist** at the pin. The Otherside is therefore a code job (custom chunk generator + noise router + biomes), not expressible as a plain content carry this slice: `blocked(dimension-otherside-code-job)` for travel/generation, while portal *formation* (overworld) is carried now.
- Entities: no `Registrar::entity_type`-style handle in `surface.json` (only `entity_part`, capabilities, selectors). New entity types: `blocked(no-entity-type-registration)`.
- Structures: `ancient_temple` is `minecraft:jigsaw` (data type) with 44 templates + 1 processor list: carryable as data in a later slice; not in this cut.

## Coverage table (every jar family)

| family | status |
|---|---|
| gloomslate stone line (gloomslate, cobbled_gloomslate, polished_gloomslate, gloomslate_bricks) | **tested** — declarations + self-drop loot + mineable/pickaxe tag; polished recipe crafted in game (phase 4); bricks declared (recipe carried, not separately crafted this slice) |
| otherside_portal block + heart_of_the_deep item | **tested** — portal formed in game (phase 2), broken-frame differential (phase 3) |
| remaining ~144 blocks (bloom/echo wood sets, sculk stone line, ores, gleam, signs, pots, transmitters, geyser…) | not ported (this slice) |
| remaining recipes (685 total incl. compat subtrees) | not ported except the 2 carried shaped recipes above |
| warden gear / smithing templates / soul elytra / sonorous staff / ancient compass | not ported |
| entities (13) + vanilla animation definitions + boats | blocked(no-entity-type-registration) |
| block entities (amber, pot, jaw, transmitter, signs) | not ported (need BE parts; later slice) |
| Otherside dimension, biomes, worldgen features, chunk generator | blocked(dimension-otherside-code-job) — pin surface exists (`DimensionsRegistrar`), deep code job |
| ancient_temple + gloomaze structures | not ported (data-carry candidate next slice) |
| portal travel to the Otherside | blocked(dimension-otherside-code-job) |

## Slice shape and why

The thinnest coherent vertical cut is the portal-formation path, because it is
self-contained in the overworld and exercises content + one native rule:
gloomslate-family blocks and their 2x2 shaped recipes (content), the
`otherside_portal` block (nether_portal template) and `heart_of_the_deep`
item (content), and the frame detector + `use_item_on_block` glue (native,
TDD red-first in `src/runtime.rs`: 7 tests — X/Z detection, missing top,
1-wide, blocked interior, non-frame side, heart identity).

Deviations recorded:
- Portal-cell classification treats an existing `otherside_portal` cell as
  blocking (Other) rather than empty-but-counted; net effect matches
  upstream's spawn rule (interior must contain zero portal blocks).
- Formation is restricted to `minecraft:overworld` this slice (upstream also
  allows the Otherside, which does not exist here yet).
- Heart rarity/fire-resistance cosmetics are not carried (template stick,
  `max_stack_size = 1` only).
- Textures/models are generated placeholders (see licence gate), not the
  jar's art.
- The pin's vanilla `nether_portal` template supplies the portal block's
  behaviour class and `axis` property; if the content checker refuses the
  template name this is recorded at the ladder and the template revisited.

## Verification evidence

All logs in `ports/_shared/evidence/deeperdarker/repin-11cd443/`.

- **Licence gate:** jar `neoforge.mods.toml` GPL-3.0; upstream tag `v1.4.1`
  (`f7ba235`) single GPL-3.0 `LICENSE`, `mod_license=GPL-3.0`; no asset
  licence file; Modrinth/ledger AGPL stale (see gate above).
- **TDD red:** `cargo test` with the `find_portal` stub — 2 detection tests
  FAILED, 5 passed (slot run, RED log in session transcript; green after
  implementing: **7 passed**).
- **Unit/lint ladder:** `cargo fmt` + `cargo fmt --check` clean,
  `cargo test --offline` 7/7, `cargo clippy --all-targets -- -D warnings`
  clean (`sdk-test-0.1.0.log`, `clippy-0.1.0.log`). Scoped
  `BUILD_LOCAL=1` was used for the unit/package/check/fits steps only
  (the remote runner's synced copy lacks `.horizon/sdk`); the game legs
  ran through the launcher + slot lease with `BUILD_LOCAL` unset.
- **Package:** built twice, byte-identical;
  `cargo horizon-mod check` + `fits` green (`build-0.1.0.log`,
  `check-0.1.0.log`). Final package at `ports/deeperdarker/deeperdarker.hmod`
  (sha recorded in the slice report).
- **Assets:** `tools/gen_assets.py --check` green (27 generated files,
  0 jar-derived bytes).
- **In game (main, PASS + EXIT:0):** `e2e-main-0.1.0.log` — gloomslate
  readback `deeperdarker:gloomslate[axis=y]`, unknown id refused
  (`{"error":"unknown block name"}`); complete 2x2 reinforced-deepslate
  frame + survival heart use: interact reply carries
  `"inventory_change":{"deeperdarker:heart_of_the_deep":-1}` and all four
  interior cells read `deeperdarker:otherside_portal[axis=x]`, hearts
  after use = 0; broken frame (no top bar): interior stays
  `minecraft:air`, no heart consumed; recipe: grid slots 100/101/103/104
  each 1× cobbled, result `deeperdarker:polished_gloomslate 4`,
  cobbled 4→0, polished 0→4. Launch is `--offscreen` (crafting menu
  needs a screen; headless showed `kind:"connection"`, craft_size null);
  no screenshot/visual claim is made.
- **Control (unmodded shared game, PASS + EXIT:0):** `e2e-control-0.1.0.log`
  — `give` answers `{"error":"unknown item deeperdarker:heart_of_the_deep"}`,
  heart count 0.
- **SELFTEST (FAIL + EXIT:1):** `e2e-selftest-0.1.0.log` — asserting the
  filled cell is air fails against
  `deeperdarker:otherside_portal[axis=x]`, EXIT:1.
- **Gates:** `check-slice.py deeperdarker --strict` exit 0;
  `check-e2e-logs.py deeperdarker --strict` exit 0 (3/3 logs ok).
- **Harness finds worth keeping:** teleport targets must be on the built
  platform (z=106 was off its edge, 91 blocks out of reach); 26.3 recipe
  ingredients are plain strings — the 1.21.1 `{"item": ...}` object form
  is silently skipped by the loader (empty result slot); the launcher
  build cache does not invalidate on content-only changes (needs
  `--rebuild`); `native-build` is single-flight across ports (blocked on
  another port's build PID, then proceeded).

## Next slice

Carry the ancient_temple structure data route (44 NBT templates, jigsaw
definition, degradation processor list if expressible) **or** the sculk_stone
line + gleam_gel_bricks family — decide from the processor-list expressibility
grep; prove by placing the structure's start block/pool in game and asserting
a template-only block id (e.g. a `sculk_jaw` or temple-specific block) appears,
with the unmodded control refusing the structure id.
