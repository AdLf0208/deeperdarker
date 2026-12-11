# deeperdarker — Deeper and Darker for Horizon

Slice 1 (first port): scaffolded `ports/deeperdarker` at pin `11cd443`, carrying the gloomslate stone line, the Heart of the Deep key item, and Otherside portal formation (native rule). Slice 2 (0.1.1): the ancient_temple structure data route (46 templates, 9 jigsaw pools, degradation processor) and the sculk-stone block line it references. Everything else is classified below.

| | |
|---|---|
| mod | Deeper and Darker 1.4.1 (NeoForge 1.21.1), KyaniteMods/DeeperAndDarker |
| class · tier | `content` · `deep` (ledger row; this slice is the overworld-reachable data+logic cut) |
| licence | **GPL-3.0 rank 1 (copyleft, publishable under GPL-3.0 with source)** — see gate below |
| pin | Horizon `11cd4438f756aa5ed1fb90802dfde0cf7a9e38be` + mixins `e59da9094f0c2fdda6c627fe9eff22dec6a906f0`, game 26.3, `api = "0.2"`, version `0.1.0` |
| package | `deeperdarker.hmod` 0.1.1 (slice 2; see the slice-2 section below for the recorded size/sha) · slice-1 0.1.0 was 36,672 B, SHA-256 `8cb9752f7b147fb7465060827001d691385788ea3b563193998d6d4dd2d66a72` |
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
| sculk stone line used by the temple (sculk_stone, cobbled/polished, bricks, tiles, smooth, cut, chiseled, tile stairs/slab, smooth stairs/slab/wall, cut wall, 4 sculk ores, sculk_gleam, sculk vines/tendrils + plants, ancient_vase, crystallized_amber) | **tested** (slice 2) — declarations + self-drop loot + generated art; temple templates place them; polished/bricks/tiles + gleam_gel_block recipes crafted in game (phase 6). Ore/vine/vase loot is simplified self-drop (jar: silk-touch-or-raw alternatives for ores, match-tool pools for vase/amber) |
| gleam_gel item + gleam_gel_block | **tested** (slice 2) — 3×3 recipe crafted 1 block from 9 gel in game. (The brief's `gleam_gel_bricks` id does not exist in the jar — 0 hits measured; the real ids are these.) |
| remaining ~120 blocks (bloom/echo wood sets, other wood/stone families, signs, jaw, transmitters, geyser, warden gear blocks…) | not ported |
| remaining recipes (685 total incl. compat subtrees) | not ported except the 2 slice-1 shaped recipes and the 4 slice-2 shaped recipes proved in game; the sculk chain's smelting/stonecutting/slab/stairs/wall recipes are not carried (their blocks are registered, recipes deferred) |
| warden gear / smithing templates / soul elytra / sonorous staff / ancient compass | not ported |
| entities (13) + vanilla animation definitions + boats | blocked(no-entity-type-registration) |
| block entities (amber, pot, jaw, transmitter, signs) | not ported (need BE parts; later slice) |
| Otherside dimension, biomes, worldgen features, chunk generator | blocked(dimension-otherside-code-job) — pin surface exists (`DimensionsRegistrar`), deep code job |
| ancient_temple structure (46 templates, 9 pools/46 elements, `minecraft:jigsaw` definition, structure set) | **tested** (slice 2) — `/place structure` generates it in game at a fresh anchor; signature `sculk_gleam` 0 → 8 (≥5 from any start template), `sculk_stone_tiles` 0 → 238. Natural generation still blocked (below) |
| ancient_temple_degradation processor list (1 `minecraft:rule`, 29 rules) | **tested (carried + decodes)** (slice 2) — placed temple generates through pools naming it; per-rule effect counts not separately asserted. 26.3 upgrade: block states `Name/Properties` → `id/properties`; the vase rule is `random_block_match` instead of `random_blockstate_match{safe:false}` (see slice-2 section) |
| ancient_temple chest loot tables (5) | blocked(no-carried-loot-items) — tables roll echo_log, soul_dust, grime_brick, sculk_bone etc., none registered yet; templates carried verbatim, so placed chests name tables that do not exist this slice and roll empty |
| ancient_temple mob templates (`shattered`, `sculk_snapper` entities) | blocked(no-entity-type-registration) — templates carried; the two entities do not spawn |
| ancient_temple natural generation (biome `#deeperdarker:has_structure/ancient_temple` = `deeplands` only) | blocked(dimension-otherside-code-job) — deeplands is an Otherside biome; `/place structure` bypasses the biome check (measured), natural placement waits for the dimension |
| gloomaze structure (16 templates) | not ported |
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

## Slice 2 — ancient_temple data route + sculk-stone line (0.1.1)

**Expressibility grep first (route decision before coding).** Jar measured:
46 `ancient_temple` `.nbt` templates (the brief's 44 + the 2 mob templates),
9 template-pool files (46 weighted elements, every element naming the one
processor list), 1 structure (`minecraft:jigsaw`, start pool
`ancient_temple/basement`, `beard_box`, size 7), 1 structure set
(`random_spread`, salt 40510257), biome tag `#deeperdarker:has_structure/
ancient_temple` = `deeperdarker:deeplands` only, and
`ancient_temple_degradation.json` = 1 `minecraft:rule` processor with 29
rules (3 on deepslate_bricks, 16 blockstate rules on brick stairs, tiles,
cobbled, vase→air, sensor/shrieker→vein, raw blocks→sculk ores,
diamond ore→sculk stone, diamond block→diamond ore).
Pin surface: jigsaw structures/pools are the game's data route
(`start.rs` reads the same fields incl. `use_expansion_hack`;
`above_bottom` start heights are supported); the processor types are
supported — `minecraft:rule` plus `random_block_match` /
`random_blockstate_match` / `always_true`
(`horizon-world/src/worldgen/rule_test.rs:162-163`, location predicates at
`processor.rs:105`); the template reader accepts 1.21.1 `Name`/`Properties`
palettes and reads unknown blocks as air (`template.rs:180-192`), so
templates carry byte-verbatim. **Verdict: temple route taken** (no fallback
switch needed); the sculk-stone line is carried as its dependency (all 20
deeperdarker blocks in the palettes + the processor's iron/copper/gold ore
outputs, or the processor list fails to decode on unknown blocks), plus the
cobbled/polished intermediates and the gleam gel pair. The brief's
`gleam_gel_bricks` id does not exist in the jar (0 hits); the real family is
`gleam_gel` + `gleam_gel_block` + `sculk_gleam`, and that is what shipped.

**Carry shape.** `tools/carry_temple.py` (reproducible, `--check` green)
writes: 46 templates byte-verbatim; pools/structure/set/tags verbatim; the
processor list with the one required 26.3 upgrade — block states
`{Name, Properties}` → `{id, properties}` (the old shape fails the whole
list) — and the one sanctioned semantic rewrite: the `ancient_vase` rule
becomes `random_block_match` (probability 0.25 unchanged) because this port
registers the vase on the `decorated_pot` template without upstream's
`safe` property; every vase in the templates is `safe=false`, so the
temple-visible behaviour is identical. Declarations/loot for the 26 new
blocks (self-drop tables; ore/vase/amber loot simplified — see coverage
table), the 4 proved recipes, `gleam_gel` item declaration, pickaxe-tag
extension, jar lang names. `tools/gen_assets.py` generates all new art
(164 files total, `--check` green). `tools/verify_temple.py` independently
re-measures jar vs port (template bytes, pool wiring, all 29 probabilities
in jar order, vase rewrite, 23 referenced blocks declared, start-template
gleam 8/8/8/5) — exit 0.
**Byte accounting:** carried jar data = templates 162,384 B verbatim +
worldgen JSON 33,671 B (pools/structure/set/tags verbatim, processor
upgraded); generated art (textures/models/blockstates/items) = 0
jar-derived bytes. Lang labels are the jar's words (data, not art).

**TDD.** Red first: new runtime tests (temple counts, degradation table,
signature guarantee) against missing constants → slot run exit 101
(E0425 ×17, first slot run this slice). Implemented as pure data in
`src/runtime.rs` (`TEMPLE_*`, `DEGRADATION_RULES`, `rules_for_block`) →
**10/10 pass** (7 portal + 3 temple). Ladder (`tools/check.sh`, one lease,
scoped `BUILD_LOCAL=1` for unit/package/check/fits only): fmt clean (one
`fmt --check` failure caught and fixed mid-slice), clippy `-D warnings`
clean, carry/gen `--check` OK, verify_temple OK, package built twice
byte-identical, `check` + `fits` (`11cd443 made for`) green.
Package **0.1.1**: 234,157 B, SHA-256
`ead738422c7f672c86efb5f6c33b01d4f11046691641458807c4169dc84096ed`
(303 entries; bumped because bytes changed).

**In game (slot-leased launcher legs, BUILD_LOCAL unset).**
Signature derived before playing: `sculk_gleam` occurs only in the four
start templates (8/8/8/5) and no degradation rule touches it, so ≥5 after
placement is guaranteed; search volume x/z ±32, y[-64,159] around the
anchor (the sampled `above_bottom` start height is not the requested y).

- Main (`e2e-main-0.1.1.log`, PASS + EXIT:0): slice-1 legs green
  (portal 4 cells axis=x, heart consumed; broken frame refused; gloomslate
  recipe 4 polished, ingredients consumed), then temple:
  `Generated structure "deeperdarker:ancient_temple" at 400, 64, 400`,
  sculk_gleam **0 → 8**, sculk_stone_tiles 0 → 238; recipes: cobbled
  4→0 / polished 0→4, polished 8→4 / bricks 0→4, bricks 8→4 / tiles 0→4,
  gleam_gel 9→0 / gleam_gel_block 0→1.
- Control, unmodded shared game (`e2e-control-0.1.1.log`, PASS + EXIT:0):
  heart refused; `place structure` answers
  `There is no structure with type "deeperdarker:ancient_temple"`, gleam 0.
- SELFTEST portal (`e2e-selftest-0.1.1.log`, FAIL + EXIT:1) and
  SELFTEST=structure temple (`e2e-selftest-temple-0.1.1.log`,
  FAIL + EXIT:1): asserting gleam-free against the measured 8.
- Gates: `check-slice.py deeperdarker --strict` exit 0;
  `check-e2e-logs.py deeperdarker --strict` exit 0 (7/7 logs ok).

Blocked parts stand recorded in the coverage table: chest loot
(`blocked(no-carried-loot-items)`), mob entities
(`blocked(no-entity-type-registration)`), natural generation in deeplands
(`blocked(dimension-otherside-code-job)`), vase pot behaviour
(`blocked(no-ancient-vase-block-entity)` — cube-on-decorated-pot-template
placeholder; its block appears in templates).

## Next slice

Carry the five ancient_temple chest loot tables with the item families they
roll (echo_log, soul_dust, grime_brick, sculk_bone, sculk_stone already
carried, plus the remaining ids measured from the tables) — registers the
loot items as content (generated art), transforms the tables to 26.3, and
proves by placing the temple at a fresh anchor, interacting with a placed
temple chest (`ctl container`), and asserting ≥1 rolled stack with every
id inside the carried table's union, control refusing a loot item id,
SELFTEST inverting the stack assertion. It closes the one
`blocked(no-carried-loot-items)` hole this slice left in the temple route
without touching the dimension/entity gaps.
