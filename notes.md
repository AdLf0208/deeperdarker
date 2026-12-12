# deeperdarker — Deeper and Darker for Horizon

Slice 1 (first port): scaffolded `ports/deeperdarker` at pin `11cd443`, carrying the gloomslate stone line, the Heart of the Deep key item, and Otherside portal formation (native rule). Slice 2 (0.1.1): the ancient_temple structure data route (46 templates, 9 jigsaw pools, degradation processor) and the sculk-stone block line it references. Slice 10 (0.1.9): the glowing vegetation set (6 blocks + `bloom_berries`). Slice 11 (0.1.10): the lite-block pair (`lite_block`, `bordered_lite_block`) plus the standalone `lite` item. Slice 12 (0.1.11): `gloomy_sculk` + `soundproof_glass`. Slice 13 (0.1.12): `gloomy_grass` + `ice_lily`. Slice 14 (0.1.13): `gloomy_cactus` + `lily_flower`. Slice 15 (0.1.14): `gloomy_geyser` + `infested_sculk` + `porous_sculk_gleam` (the remaining-4 row minus blocked `sculk_jaw`). Slice 16 (0.1.15): `sculk_jaw` declaration piece (the last blockstate; BE behaviours blocked per piece). Everything else is classified below.

| | |
|---|---|
| mod | Deeper and Darker 1.4.1 (NeoForge 1.21.1), KyaniteMods/DeeperAndDarker |
| class · tier | `content` · `deep` (ledger row; this slice is the overworld-reachable data+logic cut) |
| licence | **GPL-3.0 rank 1 (copyleft, publishable under GPL-3.0 with source)** — see gate below |
| pin | Horizon `11cd4438f756aa5ed1fb90802dfde0cf7a9e38be` + mixins `e59da9094f0c2fdda6c627fe9eff22dec6a906f0`, game 26.3, `api = "0.2"`, version `0.1.15` |
| package | `deeperdarker.hmod` 0.1.15 (slice 16, 578,415 B, SHA-256 `1a5038a2232e19460c1f436c6ffdb77af7959df3e010695501893e2c31a3bba7`, 1422 entries; see the slice-16 section below) · slice 15 0.1.14 was 574,291 B, SHA-256 `0c95183517fb3936abf8b8faa0658086c94c0e2eb3b7f23d8c7194106dd6b3be`, 1412 entries; see the slice-15 section below · slice 14 0.1.13 was 563,560 B, SHA-256 `a492c8fbfe7dd53f51fc19df6dfed408cb842a1c744f840bed035bd4b2847325`, 1379 entries · 0.1.13 (slice 14, 563,560 B, SHA-256 `a492c8fbfe7dd53f51fc19df6dfed408cb842a1c744f840bed035bd4b2847325`, 1379 entries; see the slice-14 section below) · slice 13 0.1.12 was 557,784 B, SHA-256 `34d5b71a994d0567f24d9c832bbed1409304523f93d56320d5f6bf8d9ca8d3db`, 1362 entries · slice 12 0.1.11 was 551,815 B, SHA-256 `47710ee6d27284704b403f62a27b21552548ff90001dd9ef90c1e4f811755cdd`, 1344 entries · slice-11 0.1.10 was 545,895 B, SHA-256 `40308c5dcb6e396bb8fe27896d181d513a8be3fd4f10682d6b86ca80b0d1db29`, 1325 entries · slice-10 0.1.9 was 539,387 B, SHA-256 `f50bc30bf2ab8ede2bae1900ff885a13b96273dfbd20cfad477e22130c5d7384`, 1304 entries · slice-9 0.1.8 was 525,392 B, SHA-256 `9913a64c35ad23e959b04e4f4ac55ecbf8bf96f95353dc5b9bcbe9c1e97e43d3` (1256 entries) · slice-8 0.1.7 was 510,976 B, SHA-256 `a81b8eb42979e3c4a7c3dd9d29416b0607763187057055c9185d540f8851707e` (1210 entries) · slice-7 0.1.6 was 448,903 B, SHA-256 `104ad64f622acb7220850ecc8d63eea810fa66da722abcaa656acb3a8ee94885` (1016 entries) · slice-6 0.1.5 was 418,751 B, SHA-256 `c84e22199233b8e809c93b822cde393ed86fe144d43454d0fd0fc5d1706443ac` (922 entries) · slice-5 0.1.4 was 334,186 B, SHA-256 `7ea20391cf134929bc75da3aa8c2b47439960d10a52bd1f33db9f996609902f2` (651 entries) · slice-4 0.1.3 was 299,111 B, SHA-256 `c4fffe96c330cf9da50483471debd4947516f49e12f1ef3406bef3e8fe9e8c74` · slice-3 0.1.2 was 251,130 B, SHA-256 `37c71ded5451785a43b3459f4d248f503ab0e42fbf2f92bdd1d006d981647a81` · slice-2 0.1.1 was 234,157 B, SHA-256 `ead738422c7f672c86efb5f6c33b01d4f11046691641458807c4169dc84096ed` · slice-1 0.1.0 was 36,672 B, SHA-256 `8cb9752f7b147fb7465060827001d691385788ea3b563193998d6d4dd2d66a72` |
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
| echo wood set (echo_log slice 3 + echo_wood, stripped_echo_log/wood, echo_planks, stairs/slab/fence/fence_gate/door/trapdoor/button/pressure_plate/sign+wall/hanging+wall signs, echo_leaves, echo_sapling, potted_echo_sapling, echo_soil) | **tested** (slice 4) — declarations + self-drop loot (potted/wall-sign forms drop their jar pools/items) + generated art; planks crafted from 1 log, stairs/wood/stripped_wood shaped crafts, leaves/sapling/soil placed+readback, axe strip log→stripped in game. Leaves/door loot simplified (see slice-4 section) |
| bloom wood set (blooming_stem, stripped_blooming_stem, bloom_planks + stairs/slab/fence/fence_gate/door/trapdoor/button/pressure_plate/sign+wall/hanging+wall signs, blooming_moss_block, blooming_sculk_stone, potted_blooming_stem) | **tested** (slice 5) — declarations + self-drop loot (potted drops pot+stem, wall signs drop standing) + generated art; stem properties ride the mushroom_stem template's six pipe booleans; planks crafted from 1 stem, stairs shaped craft, moss/sculk/stem placed+readback, axe strip stem→stripped in game. Blooming_sculk_stone loot simplified (see slice-5 section) |
| gloomslate dressed-stone family (gloomslate/cobbled/polished/brick stairs/slab/wall + brick fence, cut/smooth/tiles bases + variants, chiseled; 26 new blocks) | **tested** (slice 6) — declarations + self-drop loot + generated art; 25 shaped + 46 stonecutting + 2 smelting recipes carried (stonecutting loader verdict in the slice-6 section); tiles crafted from bricks and polished slab crafted/placed in game. Slab loot half-condition simplified (see slice-6 section) |
| gloomslate ore line (8 `gloomslate_*_ore` blocks, `enriched_gloomslate_bricks`, `gloomslate_light`, `gloomslate_pot`) | **tested** (slice 7) — declarations (`deepslate_*_ore` / `deepslate_bricks` / `glowstone` / `decorated_pot` templates) + loot (8 ore tables transformed to the vanilla alternatives shape; enriched/light/pot simplified self-drop, deviations recorded) + generated art; 8 smelting + 8 blasting ore recipes and the shaped light recipe carried (pot recipe recorded-not-carried, verdict in the slice-7 section); iron ore smelted and blasted to 1 iron ingot, light crafted, ore placed/readback in game |
| sculk-stone variants + sculk ores (15 variant forms + 4 `sculk_stone_*_ore`) | **tested** (slice 8) — declarations (`deepslate_brick_*` / `deepslate_*_ore` templates) + loot (4 ore tables transformed; variants simplified self-drop, slab half-condition deviation recorded) + generated art; 15 shaped + 28 stonecutting + 4 smelting + 4 blasting recipes carried, 26 Mekanism compat recipes recorded-not-carried (verdict in the slice-8 section); brick stairs crafted, coal ore smelted to 1 coal, variant placed/readback in game |
| sculk grime line (`sculk_grime`, `sculk_grime_bricks` plural base, `sculk_grime_brick_slab/stairs/wall` singular-brick variants) | **tested** (slice 9) — declarations (`dirt` / `deepslate_bricks` / `deepslate_brick_*` templates) + loot (`sculk_grime` alternatives transformed: silk-touch self else 2–4 `grime_ball`; bricks/variants simplified self-drop, slab half-condition deviation recorded) + generated art; 5 shaped + 3 stonecutting + 1 smelting (`grime_brick`) recipes carried, 0 jar compatibility recipes for these blocks (verdict in the slice-9 section); brick stairs crafted, variant placed/readback in game. No dedicated grime behaviour class in the jar (vanilla Block/Slab/Stair/Wall registrations); its worldgen roles ride `blocked(dimension-otherside-code-job)` |
| glowing vegetation set (`glowing_flowers`, `glowing_grass`, `glowing_roots`, `glowing_roots_plant`, `glowing_vines`, `glowing_vines_plant` + `bloom_berries` item) | **tested** (slice 10) — declarations (`pink_petals` / `hanging_roots` / `weeping_vines(_plant)` / `cave_vines(_plant)` templates) + 5 transformed loot tables (`glowing_vines` ships none in the jar) + hoe/axe/flowers/climbable tag merges + generated art; 0 jar recipes (walked every recipe subtree); growth differential, berry pick and six-form readbacks in game. Light levels `blocked(no-measured-light-level)`; growth/bonemeal/berry-pick ride the template behaviour classes (see slice-10 section) |
| lite-block pair (`lite_block`, `bordered_lite_block`) + `lite` item | **tested** (slice 11) — declarations (`deepslate` templates) + transformed self-drop loot + generated art; `lite` declared (jar `DDItems` + item model/lang census); 3 jar recipes carried (2x2 compression, shapeless decompression, bordered cross) and all crafted in game; pickaxe tag gains `bordered_lite_block` only (jar-exact); `enriched_gloomslate_bricks` loot now transformed (cobbled + 1-in-5 `lite`) and mining-proven. Light levels `blocked(no-measured-light-level)` (see slice-11 section) |
| gloomy_sculk + soundproof_glass | **tested** (slice 12) — declarations (`sculk` / `glass` templates) + transformed loot (gloomy: single silk-touch-gated pool, no else pool; soundproof: survives-explosion self-drop) + generated art; hoe tag gains `gloomy_sculk`, `impermeable`/`occludes_vibration_signals`/`c:glass_blocks` tags carry `soundproof_glass`; the jar's 1 shaped soundproof recipe crafted in game, gloomy mined without silk touch drops nothing (parsed `"drops":{}`), soundproof mined drops itself. Gloomy bonemeal spread `blocked(no-gloomy-sculk-bonemeal-spread)`, light levels `blocked(no-measured-light-level)`, pneumaticcraft compat entry `blocked(pneumaticcraft:heat_properties)` (see slice-12 section) |
| gloomy_grass + ice_lily | **tested** (slice 13) — declarations (`short_grass` template; `lily_pad` template plus own `has_flower` boolean via the pin's `state_properties` channel) + transformed loot (gloomy: shears-gated self-drop, no else pool; ice_lily: survives-explosion self-drop) + generated art; axe tag gains both ids and the `inside_step_sound_blocks`/`sword_efficient` families slice 10 left incomplete are now carried whole per the jar lists; 0 jar recipes for either block (census across every recipe subtree). Custom placement soils and ice_lily's `useItemOn`/`entityInside` interactions `blocked(...)`, light levels `blocked(no-measured-light-level)` (see slice-13 section) |
| gloomy_cactus + lily_flower | **tested** (slice 14) — declarations (`cactus` template with its `{age}` state; `poppy` template plus own `waterlogged` boolean) + transformed survives-explosion loot for both + generated art; small_flowers block/item tags carry lily_flower whole; the jar's 1 recipe for the pair (vanilla-namespace smelting gloomy_cactus -> orange_dye) carried in the mod's own namespace and smelted in game; createaddition:plants recorded-not-carried (packager refuses third-party namespaces, measured); placement soils, lily_flower item-side useOn and stew effect `blocked(...)`, light levels `blocked(no-measured-light-level)`; cactus growth rides the template class by pin citation, not proven in game (vanilla differential rig failed identically — see slice-14 section) |
| gloomy_geyser + infested_sculk + porous_sculk_gleam (the remaining-4 row minus sculk_jaw) | **tested** (slice 15) — declarations (`sculk` template; porous plus own `gel_level` enum 0..6) + transformed loot (geyser: single silk-gated self-drop, no else pool; infested: single silk-gated pool naming `minecraft:sculk`; porous: survives-explosion self-drop) + hoe tag gains the three in jar order + generated art; 0 jar crafting recipes for the three (geyser's one hit is the pneumaticcraft compat entry, recorded-not-carried); geyser/infested mined without silk touch drop nothing, porous mined drops itself in game; geyser animate-tick/step-on, infested step-on/spawn-after-break, porous random-tick/use-item-on/analog-output and all three light levels `blocked(...)` (see slice-15 section) |
| sculk_jaw (the last blockstate, 149/149 after slice 16) | **tested** (slice 16) — declaration (`sculk` template + own `biting`/`can_bite` booleans) + silk-gated self-drop loot transformed + hoe tag (last) + generated art; bare/`biting=true,can_bite=true`/ore-form readbacks and no-silk mining (drops nothing) in game; 0 jar recipes. Its block-entity behaviours stay blocked per piece — `blocked(no-sculk-jaw-block-entity)`/`-tick`/`-step-on`/`-entity-inside`/`-xp-steal`/`-on-remove`/`-collision-shape`, `blocked(no-measured-light-level)` — pin surfaces exist by symbol but exact semantics are derivation-absent (unread bytecode bodies); its `ore_sculk_jaw` worldgen rides `blocked(dimension-otherside-code-job)` (see slice-16 section) |
| remaining recipes (685 total incl. compat subtrees) | not ported except the 2 slice-1 shaped recipes, the 4 slice-2 shaped recipes, the 13 slice-4 echo-wood recipes, the 11 slice-5 bloom recipes, the 73 slice-6 dressed-stone recipes, the 17 slice-7 oreline recipes, the 51 slice-8 sculkvariants recipes and the 9 slice-9 grime recipes, and 0 slice-10 glowing-vegetation recipes (the jar ships none for that family, measured across every recipe subtree), the 3 slice-11 lite recipes (all three crafted in game; the enriched_gloomslate_bricks loot table is also carried transformed since slice 11), and the 1 slice-12 soundproof_glass recipe (crafted in game; gloomy_sculk has no jar crafting recipe — its one recipe-subtree hit is a pneumaticcraft heat-properties compat entry, recorded-not-carried), and 0 slice-13 grasslily recipes (the jar ships none for gloomy_grass/ice_lily, measured across every recipe subtree), and the 1 slice-14 cactusflower recipe (the jar's vanilla-namespace smelting `minecraft:orange_dye` for gloomy_cactus, carried in the mod's own namespace as `orange_dye_from_gloomy_cactus` because the packager refuses vanilla-namespace recipe files — measured — and smelted in game; lily_flower has 0 jar recipes in any namespace), and 0 slice-15 remaining4 crafting recipes (the jar ships none for gloomy_geyser/infested_sculk/porous_sculk_gleam in any namespace, measured across every recipe subtree; gloomy_geyser's one hit is the pneumaticcraft heat-properties compat entry, recorded-not-carried) (tiles + polished slab + light + brick stairs crafted, ores smelted/blasted in game; the rest of each family carried, not separately crafted); the echo/bloom boat/chest-boat recipes are not carried (no boat entity/block carried yet); the 57 Mekanism/Create compatibility crushing/enriching recipes for the gloomslate family and the 26 Mekanism compatibility recipes for the sculk variants are not carried (other mods' machine types) |
| warden gear / smithing templates / soul elytra / sonorous staff / ancient compass | not ported |
| entities (13) + vanilla animation definitions + boats | blocked(no-entity-type-registration) |
| block entities (amber, pot, jaw, transmitter, signs) | not ported (need BE parts; later slice) |
| Otherside dimension, biomes, worldgen features, chunk generator | blocked(dimension-otherside-code-job) — pin surface exists (`DimensionsRegistrar`), deep code job |
| ancient_temple structure (46 templates, 9 pools/46 elements, `minecraft:jigsaw` definition, structure set) | **tested** (slice 2) — `/place structure` generates it in game at a fresh anchor; signature `sculk_gleam` 0 → 8 (≥5 from any start template), `sculk_stone_tiles` 0 → 238. Natural generation still blocked (below) |
| ancient_temple_degradation processor list (1 `minecraft:rule`, 29 rules) | **tested (carried + decodes)** (slice 2) — placed temple generates through pools naming it; per-rule effect counts not separately asserted. 26.3 upgrade: block states `Name/Properties` → `id/properties`; the vase rule is `random_block_match` instead of `random_blockstate_match{safe:false}` (see slice-2 section) |
| ancient_temple chest loot tables (5) | **tested** (slice 3) — all five carried in 26.3 shape; placed temple chests rolled live loot in game (40 stacks over 6 chests, incl. new sculk_bone/grime_ball). One entry blocked: the basement table's catalysis book, `blocked(deeperdarker:catalysis)` (see slice-3 section) |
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

## Slice 3 — ancient_temple chest loot tables + item families (0.1.2)

**Inventory first (from the jar, before playing).** The five tables are
`data/deeperdarker/loot_table/chests/ancient_temple_{apex,basement,
fountain,secret,storage}.json` (ids `deeperdarker:chests/ancient_temple_*`,
the names the temple templates' chest block entities carry). Rolled-id
union measured from the tables: **52 ids** — 40 vanilla + 12 deeperdarker.
Of the 12, two were already declared (`sculk_stone`, `crystallized_amber`);
the rest are one new block (`echo_log`, storage table) and nine new plain
items: `grime_ball`, `grime_brick`, `resonarium_upgrade_smithing_template`,
`sculk_bone`, `sculk_transmitter`, `soul_crystal`, `soul_dust`,
`warden_carapace`, `warden_upgrade_smithing_template`. Pool rolls are
uniform 3-6 (apex/basement/fountain), 3-5 (storage), 3-6 + a guaranteed
1-roll pool (secret, always `sculk_transmitter`); functions in play are
`set_count`, `set_damage`, `enchant_with_levels`, `enchant_randomly`,
`set_potion` — all present at the pin (`loot.rs`). One entry cannot be
carried: the basement table's weight-1 `minecraft:book` with
`enchant_randomly` options `deeperdarker:catalysis` — that enchantment's
effect type (`deeperdarker:catalyze_environment`) is Java code, so the
entry is omitted and recorded **`blocked(deeperdarker:catalysis)`** for
that entry only. The same table's other book (on_random_loot) is carried.

**Carry shape.** `tools/carry_loot.py` (reproducible, `--check` green)
transforms each jar table to the 26.3 shape: `functions` → `modifier`
(object for one, array for several), `"add": false` and zero
`bonus_rolls`/`quality` dropped, integral floats → ints; pools, rolls,
entries, weights and order preserved. It also writes echo_log's
self-drop block loot (singular `condition` shape). Declarations: nine
stick-template items + `echo_log` on the oak_log template (hardness 2.0;
first cut's `"sounds": "minecraft:wood"` was rejected by the game —
not a block id — and removed; the template's wood sounds stand).
Generated art via `tools/gen_assets.py` (198 files, `--check` green):
flat-colour item textures/models and a cube_column log (side/top
textures, three axis orientations). Jar lang names carried (both
smithing templates read "Smithing Template" in the jar).
**Byte accounting:** jar loot-table data carried = 40,265 B (the five
source tables; 33,994 B on disk after the 26.3 transform); generated
textures/models = **0 jar-derived bytes**. `tools/verify_loot.py`
independently re-derives the expected entries from the jar (catalysis
entry excluded), checks every deeperdarker union id is declared and
every vanilla id exists in the prepared 26.3 resources — exit 0.

**TDD.** Red first: `verify_loot.py` against the pre-slice port failed
exit 1 (all five tables missing, union 0, echo_log loot missing); the
runtime census constants/test (`LOOT_TABLE_IDS`, `LOOT_DEEPERDARKER_UNION`,
`LOOT_NEW_ITEM_IDS`, `LOOT_NEW_BLOCK_IDS`, `LOOT_BLOCKED_ENTRIES`) were
written against that census. Green after the carry: **11/11** unit tests
(10 prior + census), clippy `-D warnings` clean, fmt clean,
carry/gen/verify checks green, package built twice byte-identical,
`check` + `fits` green (ladder `check-0.1.2.log`, `CHECK_EXIT:0`).
Package **0.1.2**: 251,130 B, SHA-256
`37c71ded5451785a43b3459f4d248f503ab0e42fbf2f92bdd1d006d981647a81`
(353 entries).

**In game (slot-leased launcher legs, BUILD_LOCAL unset).** Loot
derivation before playing: the temple's sampled start height puts its
pieces below the chunks loaded at the anchor, so the harness locates
the gleam signature by subdividing `ctl blocks` boxes (32³ then 8³,
server-side), teleports into the temple, then `find-block chest 128`
and reads each chest's `LootTable` with `data get block`.
- Main (`e2e-main-0.1.2.log`, PASS + EXIT:0): slice-1/2 legs green
  (portal, broken frame, gloomslate + sculk recipes), gleam 0 → 8,
  then 6 temple chests inspected (fountain + apex tables named):
  **40 stacks, every id in the 52-id union**, including new
  `deeperdarker:sculk_bone` and `deeperdarker:grime_ball` stacks
  (parsed `ctl container` JSON in the log). Three fountain chests
  read empty after all interact offsets — unopened, not rolled-empty
  (fountain's first pool has no `empty` entry); the ≥1-stack assertion
  is over the inspected set.
- Control (`e2e-control-0.1.2.log`, PASS + EXIT:0): unmodded game
  refuses `deeperdarker:soul_dust` (`unknown item`), heart count 0,
  temple structure refused, gleam 0.
- SELFTEST=loot (`e2e-selftest-loot-0.1.2.log`, FAIL + EXIT:1): the
  stack-count assertion inverted against 42 rolled stacks.
- Gates: `check-slice.py deeperdarker --strict` exit 0;
  `check-e2e-logs.py deeperdarker --strict` exit 0 (see slice report).
- Harness finds: an invalid `sounds` value in a block declaration
  crashes the client at load (`sounds minecraft:wood is not a block`
  in the game log) — use a block id or omit; a chest screen left open
  blocks the next interact (close it); tp+interact can race under
  load (retry).

Deviations: `sculk_transmitter`'s linked-state model variant (jar
predicate `deeperdarker:linked`) is not carried — plain generated item
only; the item itself rolls from the secret table as carried. The
apex table's `enchant_with_levels`+`set_damage` on `warden_carapace`
and `enchanted_golden_apple` are carried verbatim (the pin's loaders
accept them; damage is a no-op without max_damage). Standing blocked
rows unchanged: natural generation
`blocked(dimension-otherside-code-job)`, mobs
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`.

## Slice 4 — echo wood set around echo_log (0.1.3)

**Changelog 0.1.3.** The echo wood set is carried around the
slice-3 `echo_log`: 20 new block declarations (`echo_wood`,
`stripped_echo_log`, `stripped_echo_wood`, `echo_planks`, `echo_stairs`,
`echo_slab`, `echo_fence`, `echo_fence_gate`, `echo_door`,
`echo_trapdoor`, `echo_button`, `echo_pressure_plate`, `echo_sign` +
`echo_wall_sign`, `echo_hanging_sign` + `echo_wall_hanging_sign`,
`echo_leaves`, `echo_sapling`, `potted_echo_sapling`, `echo_soil`),
the jar's 13 shaped recipes for them, the `deeperdarker:echo_logs`
tag (echo_log/echo_wood/stripped_echo_log/stripped_echo_wood) and the
mineable/axe tag, self-drop loot per block, and generated art. A
native axe-strip rule maps `echo_log` → `stripped_echo_log` and
`echo_wood` → `stripped_echo_wood` (pure `strip_target` in
`runtime.rs`, census-tested).

**Inventory first (measured on the 1.4.1 jar).** The jar ships 21
`echo_*` blockstates (149 blockstates in total): the 20 above plus
`echo_log` (declared in slice 3). Recipes carried are the jar's
`echo_planks` (shapeless, `#deeperdarker:echo_logs` → 4 planks),
`echo_wood` and `stripped_echo_wood` (2×2 of logs → 3),
`echo_stairs`, `echo_slab`, `echo_fence`, `echo_fence_gate`,
`echo_door`, `echo_trapdoor`, `echo_button`, `echo_pressure_plate`,
`echo_sign`, `echo_hanging_sign` — patterns/results verified verbatim
against the jar by `tools/verify_echo.py`. The jar's `echo_boat` /
`echo_chest_boat` recipes are **not** carried (no boat block/entity in
this port yet) and are recorded in the coverage table.

**Carry shape + schema validation.** `tools/carry_echo.py`
(reproducible, `--check` green: 90 files) validates every declaration
against the pin before writing: templates must be vanilla blocks in
the prepared 26.3 facts, declarations emit only `template`, `item`,
`wall_block` and `properties`, and **no `sounds` field is emitted at
all** — slice 3's crash (`sounds minecraft:wood is not a block`)
proved the pin wants a block id there, and the oak/soul-soil
templates already supply wood/soil sounds, so the field is omitted
rather than guessed. Templates: oak wood/log/planks family for the
wood set, oak leaves/sapling/potted sapling for the plant forms,
soul soil for `echo_soil`; wall-sign/potted forms set `"item": false`
and the standing/hanging signs name their wall form via `wall_block`.
Loot is simplified self-drop (singular 26.3 `condition`, slices 1–3
precedent); `potted_echo_sapling` keeps its two-pool jar shape
(flower pot + sapling) and wall signs drop their standing form's
item, as vanilla's do. Generated art: `tools/gen_assets.py --check`
green (284 files total); jar-derived asset bytes **0**.
`tools/verify_echo.py` independently re-measures the carry against
the jar (20 blocks declared with pin-valid templates and no
`sounds`, 13 recipes pattern-equal to the jar, every
ingredient/output declared or vanilla, every block's loot names a
declared item, echo_logs/mineable-axe tags match the jar) — exit 0.

**TDD.** Red first (`unit-red-echowood.log`, exit 101): the
`strip_target` census tests fail to compile against the pre-slice
runtime (`strip_target` not found, 15 errors). Green after the carry:
**13/13** unit tests (11 prior + `echo_wood_census_matches_the_jar_inventory`
+ `axe_strip_mapping_matches_the_jar_wood_pairing`), clippy
`-D warnings` clean, fmt clean, carry/gen/verify checks green,
package built twice byte-identical, `check` + `fits` green (ladder
`check-0.1.3.log`, `CHECK_EXIT:0`). Package **0.1.3**: 299,111 B,
SHA-256 `c4fffe96c330cf9da50483471debd4947516f49e12f1ef3406bef3e8fe9e8c74`
(528 entries). Scoped `BUILD_LOCAL=1` for the unit/package/check/fits
ladder only; game legs via launcher-game with it unset.

**In game (slot-leased launcher legs).**
- Main (`e2e-main-0.1.3.log`, PASS + EXIT:0): slice-1/2/3 legs green
  in the same run (portal formed, broken frame refused, gloomslate +
  sculk recipes, temple placed gleam 0 → ≥5, 6 temple chests rolled
  39 stacks in the carried union). Echo set: `echo_planks` crafted
  from 1 `echo_log` (result slot `deeperdarker:echo_planks 4`, log
  1 → 0 parsed); `echo_leaves` placed/readback
  `deeperdarker:echo_leaves[distance=7,persistent=false,waterlogged=false]`,
  `echo_sapling[stage=0]`, `echo_soil`; shaped crafts `echo_stairs 4`
  (planks 10 → 4), `echo_wood 3` (echo_log 4 → 0), `stripped_echo_wood 3`
  (stripped_echo_log 4 → 0); axe interact strips a placed
  `echo_log[axis=y]` to `stripped_echo_log[axis=y]` (`changed:true`).
- Control (`e2e-control-0.1.3.log`, PASS + EXIT:0):
  `give deeperdarker:echo_planks` answered
  `{"error":"unknown item deeperdarker:echo_planks"}` on the unmodded
  shared game (heart/soul_dust likewise refused, temple refused,
  gleam 0).
- SELFTEST=echowood (`e2e-selftest-echowood-0.1.3.log`, FAIL +
  EXIT:1): asserting the planks count unchanged fails against the
  real 0 → 4 craft — the inversion guard on the planks assertion.
- No screenshot/visual claim is made (headless legs, no rendered
  output to inspect).

Deviations: leaves loot is simplified self-drop (the jar's
shears/silk-touch/fortune chance pools are not carried) and door loot
drops unconditionally (the jar's half condition is not modelled);
both simplify to "the block drops itself", recorded here rather than
silently. Leaves decay/flammability ride the oak_leaves template's
defaults — no pin field carries them separately. Standing blocked
rows unchanged: natural generation
`blocked(dimension-otherside-code-job)`, mobs
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`.

## Slice 5 — bloom wood set (0.1.4)

**Changelog 0.1.4.** The bloom wood set is carried: 18 new block
declarations (`blooming_stem`, `stripped_blooming_stem`, `bloom_planks`,
`bloom_stairs`, `bloom_slab`, `bloom_fence`, `bloom_fence_gate`,
`bloom_door`, `bloom_trapdoor`, `bloom_button`, `bloom_pressure_plate`,
`bloom_sign` + `bloom_wall_sign`, `bloom_hanging_sign` +
`bloom_wall_hanging_sign`, `blooming_moss_block`,
`blooming_sculk_stone`, `potted_blooming_stem`), the jar's 11 recipes
for them, the `deeperdarker:bloom_stems` tag, merged vanilla tags
(wooden/planks/signs families, mineable axe/pickaxe, dirt, flower
pots), self-drop loot, and generated art. The native axe-strip rule
gains `blooming_stem` -> `stripped_blooming_stem` (pure `strip_target`
in `runtime.rs`, census-tested).

**Inventory first (measured on the 1.4.1 jar).** 18 bloom blockstates:
stem and stripped stem are multipart on six boolean pipe properties
(`down/up/north/south/east/west`), not `axis` logs. Recipes carried:
`bloom_planks` (shapeless `#deeperdarker:bloom_stems` -> 4), `bloom_button`
(shapeless), `bloom_door`, `bloom_fence`, `bloom_fence_gate`,
`bloom_hanging_sign` (stripped stem + chain), `bloom_pressure_plate`,
`bloom_sign`, `bloom_slab`, `bloom_stairs`, `bloom_trapdoor` — patterns
and results verified verbatim against the jar by `tools/verify_bloom.py`.
Not carried: `bloom_boat`/`bloom_chest_boat` recipes (no boat entity),
the Farmer's Delight compatibility cutting recipes (compat subtree,
recorded in the 685-recipe remainder).

**Carry shape + schema validation.** `tools/carry_bloom.py`
(reproducible, `--check` green: 80 files) validates every declaration
against the pin before writing: templates must be vanilla blocks in
the prepared 26.3 facts, declarations emit only `template`, `item`,
`wall_block` and empty `properties`, and **no `sounds` field is emitted
at all** (slice 3's crash lesson). Validated property sets:
`blooming_stem`/`stripped_blooming_stem` use the `minecraft:mushroom_stem`
template — the facts state table confirms its default state carries
exactly the jar's six pipe booleans — so a placed stem reads back
`[down=true,east=true,north=true,south=true,up=true,west=true]`.
The planks family rides the oak templates, `blooming_moss_block` the
moss_block template, `blooming_sculk_stone` the sculk template, and
the potted stem the potted_oak_sapling template. Shared vanilla tag
files (echo set from slice 4) are merged, never overwritten; the
mineable/pickaxe file keeps `carry_temple.py`'s sorted-union order,
and `carry_echo.py` was taught the same merge so both `--check`s stay
green on the merged files. Loot is simplified self-drop (potted keeps
its two-pool jar shape; wall signs drop their standing form).
Generated art: `tools/gen_assets.py --check` green (355 files total);
jar-derived asset bytes **0**.

**TDD.** Red first (`unit-red-bloomwood.log`, exit 101): the census
tests reference `BLOOM_NEW_BLOCK_IDS` etc., not found in the pre-slice
runtime (13 errors). Green after the carry: **14/14** unit tests
(13 prior + `bloom_wood_census_matches_the_jar_inventory`, and the
axe-strip test extended to the stem pair), clippy `-D warnings`
clean, fmt clean, all carry/gen/verify checks green, package built
twice byte-identical, `check` + `fits` green (ladder
`check-0.1.4.log`, `CHECK_EXIT:0`). Package **0.1.4**: 334,186 B,
SHA-256 `7ea20391cf134929bc75da3aa8c2b47439960d10a52bd1f33db9f996609902f2`
(651 entries). Scoped `BUILD_LOCAL=1` for the unit/package/check/fits
ladder only; game legs via launcher-game with it unset.

**In game (slot-leased launcher legs).**
- Main (`e2e-main-0.1.4.log`, PASS + EXIT:0): slice-1-4 legs green in
  the same run (portal, broken frame, gloomslate/sculk/echo recipes,
  temple gleam 0 -> 8, 47 chest-loot stacks). Bloom set: `bloom_planks`
  crafted from 1 `blooming_stem` (result slot `deeperdarker:bloom_planks 4`,
  stem 1 -> 0 parsed); readbacks `deeperdarker:blooming_moss_block`,
  `deeperdarker:blooming_sculk_stone`, and
  `deeperdarker:blooming_stem[down=true,east=true,north=true,south=true,up=true,west=true]`;
  shaped craft `bloom_stairs 4` (planks 10 -> 4); axe interact strips a
  placed `blooming_stem` to `stripped_blooming_stem` (`changed:true` —
  first attempt at 104,200,100 was occluded by the portal frame;
  the target moved beside the player).
- Control (`e2e-control-0.1.4.log`, PASS + EXIT:0): unmodded game —
  `give deeperdarker:bloom_planks` answered
  `{"error":"unknown item deeperdarker:bloom_planks"}`.
- SELFTEST=bloomwood (`e2e-selftest-bloomwood-0.1.4.log`, FAIL +
  EXIT:1): asserting the planks count unchanged fails against the
  real 0 -> 4 craft.
- No screenshot/visual claim is made (headless legs).

Deviations: `blooming_sculk_stone` loot is simplified self-drop (the
jar's silk-touch-itself / otherwise-cobbled alternatives are not
modelled, slice-2 ore precedent) and door/slab state loot conditions
are dropped, same as echo; the stem's multipart connector visuals are
simplified to one generated cube per stem form (properties and
behaviour ride the template; only the jar's stem/vertical/horizontal
model split is not reproduced). Standing blocked rows unchanged:
natural generation `blocked(dimension-otherside-code-job)`, mobs and
boats `blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`.

## Slice 6 — gloomslate dressed-stone family (0.1.5)

**Changelog 0.1.5.** The gloomslate dressed-stone family is carried:
26 new block declarations (the `gloomslate`/`cobbled_gloomslate`/
`polished_gloomslate` stairs/slab/wall forms, the
`gloomslate_brick_*` stairs/slab/wall/fence forms, `cut_gloomslate`,
`smooth_gloomslate` and `gloomslate_tiles` with their
stairs/slab/wall variants, and `chiseled_gloomslate`), the jar's
73 recipes for them (25 shaped, 46 stonecutting, 2 smelting),
self-drop loot, the mineable/pickaxe tag merge, and generated art.
No new code: the four undecorated bases were declared in slice 1,
and this slice adds their variant forms plus the three derived
bases (cut from smooth, smooth smelted from gloomslate, tiles from
bricks) and chiseled (two brick slabs).

**Inventory first (measured on the 1.4.1 jar).** 41 gloomslate
blockstates in total; 4 were already declared (slice 1), leaving
37: this slice's 26 dressed forms plus 11 deferred (8 ores,
`enriched_gloomslate_bricks`, `gloomslate_light`, `gloomslate_pot`).
Recipes re-derived from the jar by `tools/verify_dressed.py`:
69 top-level recipes output a new dressed block (25 shaped,
43 stonecutting, 1 smelting — `smooth_gloomslate` from smelting
`gloomslate`), plus 4 completing the bases (stonecutting
`polished_gloomslate` from cobbled, `gloomslate_bricks` from
cobbled/polished, and the smelting `gloomslate` from cobbled leg
the smooth chain needs) = 73 carried. The jar's 57 Mekanism/Create
compatibility crushing/enriching recipes for this family are not
carried (other mods' machine types; recorded per-recipe verdict
below).

**Stonecutting verdict (verified before counting).** The pin loader
accepts `minecraft:stonecutting` in a package: the prepared 26.3
vanilla data ships the plain-string form
(`data/minecraft/recipe/andesite_slab_from_andesite_stonecutting.json`:
`{"type":"minecraft:stonecutting","ingredient":"minecraft:andesite",...}`),
and the pin registers that type in its crafting loader and
stonecutter station parse (`crates/horizon-client/src/crafting.rs`
`minecraft:stonecutting`, `stations.rs` Stonecutting). All 46
stonecutting recipes are therefore carried in that exact shape
(plain-string ingredient, result id/count). Smelting likewise
(2 recipes, vanilla 26.3 shape, 200t). Per-recipe verdicts:
25 shaped **carried**, 46 stonecutting **carried**, 2 smelting
**carried**, 57 compatibility crushing/enriching **not carried**
(`mekanism:crushing`/`mekanism:enriching`/`create:crushing` types
belong to mods this port does not carry).

**Carry shape + schema validation.** `tools/carry_dressed.py`
(reproducible, `--check` green: 127 files) validates every
declaration against the pin before writing: templates must be
vanilla blocks in the prepared 26.3 facts with an item, and **no
`sounds` field is emitted** (slice-3 lesson). Templates: the
`minecraft:deepslate_brick_*` stairs/slab/wall family for every
variant form, `minecraft:nether_brick_fence` for the brick fence
(there is no `minecraft:brick_fence` at the pin — checked in the
facts), and `minecraft:deepslate` for the cut/smooth/tiles/chiseled
bases (the slice-2 sculk-base precedent). Loot is simplified
self-drop (singular 26.3 `condition`, slices 1–5 precedent).
Generated art: `tools/gen_assets.py --check` green (501 files
total); jar-derived asset bytes **0**. Carried jar *data* = the 73
recipe files transformed to the 26.3 shape (15,884 B of jar recipe
source; patterns/results/counts verbatim, ingredients flattened to
plain strings) plus the 26 lang names; the jar's 59,818 B of
dressed blockstate JSON was measured, not carried.
`tools/verify_dressed.py` independently re-derives the recipe
census from the jar (25 shaped + 46 stonecutting + 2 smelting),
checks every block declared with a pin-valid template and no
`sounds`, every recipe pattern-equal to the jar, every
ingredient/output declared or vanilla, and every loot table a
self-drop — exit 0. Early load smoke: the modded game launch in
the main leg (below) loaded all 26 declarations with no crash —
the schema validation held before first load.

**TDD.** Red first (`unit-red-dressedstone.log`, exit 101): the
census test references `DRESSED_NEW_BLOCK_IDS` etc., not found in
the pre-slice runtime (15 errors). Green after the carry:
**15/15** unit tests (14 prior + `dressed_stone_census_matches_the_jar_inventory`),
clippy `-D warnings` clean, fmt clean, all carry/gen/verify checks
green, package built twice byte-identical, `check` + `fits` green
(ladder `check-0.1.5.log`, `CHECK_EXIT:0`). Package **0.1.5**:
418,751 B, SHA-256
`c84e22199233b8e809c93b822cde393ed86fe144d43454d0fd0fc5d1706443ac`
(922 entries). Scoped `BUILD_LOCAL=1` for the unit/package/check/fits
ladder only; game legs via launcher-game with it unset.

**In game (slot-leased launcher legs).**
- Main (`e2e-main-0.1.5.log`, PASS + EXIT:0): slice-1-5 legs green
  in the same run (portal, broken frame, gloomslate/sculk/echo/
  bloom recipes, temple gleam 0 -> 8, 45 chest-loot stacks).
  Dressed set: `gloomslate_tiles` crafted from 4 `gloomslate_bricks`
  (result slot `deeperdarker:gloomslate_tiles 4`, bricks 4 -> 0,
  tiles 0 -> 4 parsed); shaped craft `polished_gloomslate_slab 6`
  (polished 7 -> 4, slab 0 -> 6); placed/readback
  `deeperdarker:polished_gloomslate_slab[type=bottom,waterlogged=false]`
  at 104 200 103.
- Control (`e2e-control-0.1.5.log`, PASS + EXIT:0): unmodded game —
  `give deeperdarker:gloomslate_tiles` answered
  `{"error":"unknown item deeperdarker:gloomslate_tiles"}`.
- SELFTEST=dressedstone (`e2e-selftest-dressedstone-0.1.5.log`,
  FAIL + EXIT:1): asserting the tiles count unchanged fails against
  the real 0 -> 4 craft.
- No screenshot/visual claim is made (headless legs).

Deviations: slab loot is simplified self-drop (the jar's
half-state loot condition — a double slab drops one — is not
modelled, slice-4/5 door/slab precedent); the 57 compatibility
crushing/enriching recipes are not carried (their machine types
belong to Mekanism/Create, absent here); wall/fence connector
visuals ride the generated multipart models like slices 2/4.
Standing blocked rows unchanged: natural generation
`blocked(dimension-otherside-code-job)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`.

## Slice 7 — gloomslate ore line (0.1.6)

**Changelog 0.1.6.** The gloomslate ore line is carried: 11 new
block declarations (the 8 `gloomslate_*_ore` blocks,
`enriched_gloomslate_bricks`, `gloomslate_light`, `gloomslate_pot`),
the jar's 17 recipes for them (8 smelting, 8 blasting, 1 shaped),
the 8 transformed ore loot tables, the mineable/pickaxe tag merge,
and generated art. The pot's custom recipe is recorded-not-carried
(verdict below); the block itself is declared.

**Inventory first (measured on the 1.4.1 jar, with citations).**
149 jar blockstates; 96 were declared after slice 6, leaving 53,
of which this slice's exact set is 11: the 8 ores, enriched bricks,
light and pot (all `cube_all` blockstates, `""` variant). Ore loot
is the vanilla alternatives shape in every jar table (silk-touch
self, else raw drop: coal for coal; raw_copper set_count 2–5 for
copper; raw_gold for gold; raw_iron for iron; lapis_lazuli
set_count 4–9 for lapis; redstone set_count 4–5 with
uniform_bonus_count for redstone; diamond for diamond; emerald
for emerald), each with `ore_drops` fortune and explosion decay
except lapis (also `ore_drops`). Smelting rows (200t) and blasting
rows (100t) exist per ore, outputting the parsed vanilla drop
(`minecraft:coal`, `copper_ingot`, `diamond`, `emerald`,
`gold_ingot`, `iron_ingot`, `lapis_lazuli`, `redstone`).
`gloomslate_light` recipe: shaped cross, ` G /GSG/ G `, 4
`gloomslate` + 1 `sculk_gleam` → 1. `enriched_gloomslate_bricks`
has no top-level recipe in the jar (0 hits across all recipe
subtrees). `gloomslate_pot` recipe file is
`{"type":"deeperdarker:gloomslate_pot_recipe","category":"misc"}`
— no ingredient or result fields. Jar lang names for all 11
carried.

**Pot-type verdict (pin loader, checked first).** Recorded-not-
carried, per recipe: (1) the jar file carries no ingredient/result
to transform (unlike every machinery recipe in earlier slices);
(2) `grep -rn gloomslate_pot_recipe` over the pin crates
(`ports/_shared/pins/horizon-11cd443/crates/`) and the SDK
api-source returns 0 hits — the pin registers no such loader;
(3) per `docs/modpacks.md`, a recipe whose type no installed mod
registers is logged and skipped, so shipping the file would be
dead data. The other 17 recipes' verdicts: 8 smelting **carried**
and 8 blasting **carried** (pin loader registers
`minecraft:smelting`/`minecraft:blasting` in
`crates/horizon-client/src/crafting.rs:1977-1978`; the prepared
26.3 vanilla files `iron_ingot_from_smelting_deepslate_iron_ore.
json` / `..._blasting_...` ship the plain-string
ingredient/result shape this carry emits), 1 shaped **carried**,
1 pot **recorded-not-carried** (`blocked(deeperdarker:gloomslate_pot_recipe)`).

**Carry shape + schema validation.** `tools/carry_oreline.py`
(reproducible, `--check` green: 41 files) validates every
declaration against the pin before writing: templates must be
vanilla blocks in the prepared 26.3 facts with an item, and **no
`sounds` field is emitted** (slice-3 lesson). Templates: the
matching `minecraft:deepslate_<metal>_ore` for each ore,
`minecraft:deepslate_bricks` for enriched bricks,
`minecraft:glowstone` for the light, and
`minecraft:decorated_pot` for the pot (the slice-2 vase
precedent). Loot: the 8 ore tables are the jar tables transformed
to the 26.3 shape (silk-touch `match_tool` →
`minecraft:tool/can_silk_touch` singular condition, `functions`
→ `modifier`, `"add": false` dropped, integral floats → ints;
the prepared vanilla ore table `deepslate_iron_ore.json` is the
shape anchor); enriched/light/pot are simplified self-drop (see
deviations). Generated art: `tools/gen_assets.py --check` green
(556 files total); jar-derived asset bytes **0**.
`tools/verify_oreline.py` independently re-derives the recipe
census from the jar (8+8+1), checks every block declared with a
pin-valid template and no `sounds`, every recipe pattern/result/
cookingtime equal and plain-string, the pot verdict (jar shape,
no port file, 0 pin hits), and every ore loot's silk/raw
alternatives — exit 0. Early load smoke: the modded game launch
in the main leg loaded all 11 declarations with no crash.

**TDD.** Red first (`unit-red-oreline.log`, exit 101): the census
test references `ORELINE_NEW_BLOCK_IDS` etc., not found in the
pre-slice runtime (11 errors). Green after the carry:
**16/16** unit tests (15 prior + `oreline_census_matches_the_jar_inventory`),
clippy `-D warnings` clean, fmt clean, all carry/gen/verify
checks green, package built twice byte-identical, `check` +
`fits` green (ladder `check-0.1.6.log`, `CHECK_EXIT:0`). Package
**0.1.6**: 448,903 B, SHA-256
`104ad64f622acb7220850ecc8d63eea810fa66da722abcaa656acb3a8ee94885`
(1016 entries). Scoped `BUILD_LOCAL=1` for the unit/package/
check/fits ladder only; the game build ran in a local slot lease
(`BUILD_LOCAL=1` on the launcher build only — the remote runner
cannot run the launcher, measured `libxkbcommon-x11.so.0` missing,
exit 7) and the game legs through `build-slot.sh e2e` (kept local:
the script needs a renderer, `--offscreen`).

**In game (slot-leased launcher legs).**
- Main (`e2e-main-0.1.6.log`, PASS + EXIT:0): slice-1-6 legs green
  in the same run (portal, broken frame, gloomslate/sculk/echo/
  bloom/dressed recipes, temple gleam 0 -> 8, 46 chest-loot
  stacks). Oreline set: `gloomslate_iron_ore` smelted in a furnace
  and blasted in a blast furnace, each to exactly 1
  `minecraft:iron_ingot` with the ore slot emptied (parsed
  `ctl container` slots `[null,null,{iron_ingot 1}]` for both);
  placed/readback `deeperdarker:gloomslate_iron_ore` at 104 200
  103; shaped craft `gloomslate_light 1` from 4 `gloomslate` + 1
  `sculk_gleam` via `ctl screen` (result slot parsed,
  gloomslate 4 -> 0, gleam 1 -> 0, light 0 -> 1).
- Control (`e2e-control-0.1.6.log`, PASS + EXIT:0): unmodded game —
  `give deeperdarker:gloomslate_light` answered
  `{"error":"unknown item deeperdarker:gloomslate_light"}`.
- SELFTEST=oreline (`e2e-selftest-oreline-0.1.6.log`, FAIL +
  EXIT:1): asserting the light count unchanged fails against the
  real 0 -> 1 craft.
- No screenshot/visual claim is made (headless legs).

Deviations: `enriched_gloomslate_bricks` loot is simplified
self-drop (the jar drops `cobbled_gloomslate` plus a weight-1-in-5
`lite` item; `lite` is the undeclared `lite_block` family's item,
out of this slice, so the jar table cannot be carried faithfully —
slice-2 ore/vase precedent); `gloomslate_pot` loot is simplified
self-drop (the jar alternatives drop `minecraft:sherds`
dynamically when `cracked=true`, else copy `pot_decorations` from
the pot block entity — `blocked(no-gloomslate-pot-block-entity)`,
the slice-2 `ancient_vase` precedent); `gloomslate_light` loot is
the jar's own self-drop shape. The pot block renders as a
generated cube on the `decorated_pot` template (no decorated-pot
BE behaviour). Standing blocked rows unchanged: natural
generation `blocked(dimension-otherside-code-job)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`.

## Slice 8 — sculk-stone variants + sculk ores (0.1.7)

**Changelog 0.1.7.** The remaining sculk-stone variants and sculk
ores are carried: 19 new block declarations (the 15 variant forms
`sculk_stone_slab/stairs/wall`, cobbled/polished/brick sculk
slab/stairs/wall, `cut_sculk_stone_slab/stairs`,
`sculk_stone_tile_wall`, and the 4 `sculk_stone_*_ore` blocks
coal/emerald/lapis/redstone), the jar's 51 recipes for them
(15 shaped, 28 stonecutting, 4 smelting, 4 blasting), the 4
transformed ore loot tables, the mineable/pickaxe tag merge, and
generated art. Declared blocks now 126 of 149 jar blockstates.

**Inventory first (measured on the 1.4.1 jar, with citations).**
149 jar blockstate files (150 zip entries incl. the directory
entry); 107 declared after slice 7. The jar-walked undeclared
failures of the previous slices leave exactly these 19 sculk ids
— the brief's list, artifact-wins: variant blockstates are slab
`type=` variants, stairs `facing/half/shape` variants and wall
`multipart` (up/north/south/east/west) forms; the ores are
`cube_all`. Ore loot is the vanilla alternatives shape in every
jar table (silk-touch self, else raw drop: coal for coal;
emerald for emerald; lapis_lazuli set_count 4-9 for lapis;
redstone set_count 4-5 with uniform_bonus_count for redstone),
each with `ore_drops` fortune and explosion decay. Recipes
re-derived from the jar by output id: 15 shaped (one per variant
form, patterns `###` / `#  ,## ,###` / `###,###`), 28
stonecutting (per-form legs from the base/cobbled/polished/
bricks/tiles/smooth predecessors), and per new ore one smelting
row (200t) and one blasting row (100t) to the parsed vanilla
drop (`minecraft:coal`, `minecraft:emerald`,
`minecraft:lapis_lazuli`, `minecraft:redstone`). Jar lang names
for all 19 carried.

**Per-recipe verdicts.** 15 shaped **carried**, 28 stonecutting
**carried** (pin loader registers `minecraft:stonecutting`; the
prepared 26.3 vanilla `andesite_slab_from_andesite_stonecutting`
ships the plain-string ingredient/result shape emitted — the
slice-6 anchor, re-checked), 4 smelting **carried** and 4
blasting **carried** (pin registers both types; prepared
`iron_ingot_from_smelting_deepslate_iron_ore` /
`..._blasting_...` are the shape anchors), 26 compatibility
recipes **recorded-not-carried** (`mekanism:crushing` x15 +
`mekanism:enriching` x11 under `recipe/compatibility/mekanism/`,
outputting these 19 blocks: their types belong to Mekanism,
which this port does not carry, and `verify_sculkvariants.py`
greps the pin crates for both type ids — 0 hits — so emitting
them would ship dead data, the slice-6/7 compat precedent).

**Carry shape + schema validation.** `tools/carry_sculkvariants.py`
(reproducible, `--check` green: 91 files) validates every
declaration against the pin before writing: templates must be
vanilla blocks in the prepared 26.3 facts with an item, only
closed-schema fields are emitted, and **no `sounds` field is
emitted** (slice-3 lesson). Templates: the
`minecraft:deepslate_brick_slab/stairs/wall` family for the 15
variant forms (the slice-6 dressed precedent — correct slab/
stairs/wall property shapes), `minecraft:deepslate_coal_ore` /
`deepslate_emerald_ore` / `deepslate_lapis_ore` /
`deepslate_redstone_ore` for the ores. Loot: the 4 ore tables are
the jar tables transformed to the 26.3 shape (the slice-7
transform); the 15 variants are simplified self-drop (see
deviations). Generated art: `tools/gen_assets.py --check` green
(661 files total); jar-derived asset bytes **0**.
`tools/verify_sculkvariants.py` independently re-derives the
census from the jar (15+28+4+4 carried, 15+11 compat), checks
every block declared with a pin-valid template and no `sounds`,
every recipe pattern/result/count/cookingtime equal and
plain-string, the compat verdict (jar census, no port files,
0 pin hits), and every ore loot's silk/raw alternatives — exit 0.
Carried jar *data* = the 51 recipe files transformed to the 26.3
shape plus the 4 ore loot tables transformed and the 19 lang
names; the jar's variant blockstate JSON was measured, not carried.

**TDD.** Red first (`unit-red-sculkvariants.log`, exit 101): the
census test references `SCULKVAR_NEW_BLOCK_IDS` etc., not found in
the pre-slice runtime. Green after the carry: **17/17** unit tests (16 prior + `sculkvariants_census_matches_the_jar_inventory`), clippy `-D warnings` clean, fmt clean (one fmt failure caught and fixed mid-slice), all carry/gen/verify checks green, package built twice byte-identical, `check` + `fits` (`11cd443 made for`) green (ladder `check-0.1.7.log`, `CHECK_EXIT:0`).
Package **0.1.7**: **0.1.7**: 510,976 B, SHA-256 `a81b8eb42979e3c4a7c3dd9d29416b0607763187057055c9185d540f8851707e` (1210 entries). Scoped `BUILD_LOCAL=1` for the
unit/package/check/fits ladder and the launcher game build only
(remote launcher measured broken in slice 7: missing
libxkbcommon-x11); game legs through `build-slot.sh e2e` (kept
local: `--offscreen` needs a renderer).

**In game (slot-leased launcher legs).** Main (`e2e-main-0.1.7.log`, PASS + EXIT:0): slice-1-7 legs green in the same run (portal, broken frame, gloomslate/sculk/echo/bloom/dressed/oreline recipes, temple gleam 0 -> 8, 44 chest-loot stacks). Sculkvariants set: `sculk_stone_brick_stairs 4` crafted from 6 `sculk_stone_bricks` via `ctl screen` (result slot parsed `deeperdarker:sculk_stone_brick_stairs 4`, bricks 6 -> 0, stairs 0 -> 4); `sculk_stone_coal_ore` smelted in a furnace to exactly 1 `minecraft:coal` with the ore slot emptied (parsed slots `[null,null,{minecraft:coal 1}]`); placed/readback `deeperdarker:sculk_stone_brick_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]` at 104 200 103.
- Control (`e2e-control-0.1.7.log`, PASS + EXIT:0): unmodded game — `give deeperdarker:sculk_stone_brick_stairs` answered `{"error":"unknown item deeperdarker:sculk_stone_brick_stairs"}`.
- SELFTEST=sculkvariants (`e2e-selftest-sculkvariants-0.1.7.log`, FAIL + EXIT:1): asserting the stairs count unchanged fails against the real 0 -> 4 craft.
- No screenshot/visual claim is made (headless legs).

Deviations: variant slab loot is simplified self-drop (the jar's
half-state loot condition — a double slab drops one — is not
modelled, slice-6 slab precedent); the 4 new ore loot tables are
carried transformed (unlike the slice-2 simplified self-drops on
the iron/copper/gold/diamond sculk ores, the slice-7 precedent
governs new tables). Standing blocked rows unchanged: natural
generation `blocked(dimension-otherside-code-job)`, mobs and
boats `blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`.

## Slice 9 — sculk grime line (0.1.8)

**Changelog 0.1.8.** The sculk grime line is carried: 5 new block
declarations (`sculk_grime`, `sculk_grime_bricks`, and the
singular-brick `sculk_grime_brick_slab/stairs/wall` forms — the
plural/singular split is jar-exact, resolved from the jar's
blockstate files), the jar's 9 recipes for them (5 shaped,
3 stonecutting, 1 smelting), the transformed `sculk_grime` loot
table, the pickaxe/shovel mineable tag merges, and generated art.
Declared blocks now 131 of 149 jar blockstates; `sculk_jaw`
stays `blocked(no-sculk-jaw-block-entity)`.

**Inventory first (measured on the 1.4.1 jar, with citations).**
5 grime blockstate files: `sculk_grime` and `sculk_grime_bricks`
are `""`-variant `cube_all` forms; the slab carries
`type=bottom/double/top` variants, the stairs
`facing/half/shape` variants and the wall the multipart
up/north/south/east/west forms. Recipes re-derived from the jar
by output/body: shaped `sculk_grime` (2x2 `grime_ball` -> 1),
`sculk_grime_bricks` (2x2 `grime_brick` -> 1), slab (3 bricks ->
6), stairs (`#  /## /###`, 6 bricks -> 4) and wall (6 bricks ->
6); stonecutting slab (2), stairs (1) and wall (1) from
`sculk_grime_bricks`; smelting `grime_brick` (200t,
`grime_ball` -> `grime_brick`, both items declared since
slice 3). Loot: `sculk_grime` is the alternatives shape
(silk-touch self, else `grime_ball` set_count uniform 2-4 +
explosion decay); bricks/stairs/wall are self-drops; the slab
table adds a double-state `set_count 2`. Jar tags: pickaxe
carries bricks + slab/stairs/wall; shovel carries `sculk_grime`
only. Jar lang names for all 5 carried. 0 compatibility recipes
in the jar mention a grime block (walked every
`recipe/compatibility/**` file).

**Behaviour verdict (jar code measured before carrying).** No
dedicated grime block class exists in the jar (0 classes named
`*Grime*`); `DDBlocks` declares `SCULK_GRIME` /
`SCULK_GRIME_BRICKS` as `DeferredBlock<Block>`, the slab as
`DeferredBlock<SlabBlock>`, the stairs as
`DeferredBlock<StairBlock>` and the wall as
`DeferredBlock<WallBlock>` (types re-measured by
`verify_grime.py` from the class table via a javap signature
listing). Nothing attaches spreading, random-tick or sculk
interaction behaviour to the five blocks. The base block's
data-side roles — Otherside `default_fluid` filler in
`noise_settings/otherside.json`, target block of seven ore
configured features, ground state of the sculk vegetation
patch, membership in `sculk_replaceables` /
`gloomy_sculk_replaceable` / `otherside_carver_replaceables`
and `deeplands_column_base` — are worldgen uses, covered by
the standing `blocked(dimension-otherside-code-job)` row; no
grime behaviour leg is added and no new blocked symbol is
minted for the blocks themselves.

**Per-recipe verdicts.** 5 shaped **carried**, 3 stonecutting
**carried** (pin loader registers `minecraft:stonecutting`; the
prepared 26.3 vanilla `andesite_slab_from_andesite_stonecutting`
ships the plain-string ingredient/result shape emitted — the
slice-6 anchor, re-checked), 1 smelting **carried** (pin
registers `minecraft:smelting`; prepared
`iron_ingot_from_smelting_deepslate_iron_ore` anchor; the
`grime_brick` leg completes the ball -> brick -> bricks chain,
the slice-6 completing-base precedent), compatibility recipes
**none in jar** (0 measured, so nothing is recorded-not-carried
on that axis).

**Carry shape + schema validation.** `tools/carry_grime.py`
(reproducible, `--check` green: 22 files) validates every
declaration against the pin before writing: templates must be
vanilla blocks in the prepared 26.3 facts with an item, only
closed-schema fields are emitted, and **no `sounds` field is
emitted** (slice-3 lesson). Templates: `minecraft:dirt` for
`sculk_grime` (the jar's shovel-mined, no-tool soft filler;
hardness/sounds ride the template), `minecraft:deepslate_bricks`
for the bricks base and the `minecraft:deepslate_brick_*`
slab/stairs/wall family for the variants (slice-8 precedent).
Loot: `sculk_grime`'s jar table transformed to the 26.3 shape
(slice-7 transform; raw alternative 2-4 `grime_ball`
preserved); the other four are simplified self-drop (see
deviations). Tags: pickaxe sorted-union merge (bricks +
variants); shovel preserve-and-append merge in carry_echo's
order (`echo_soil`, then `sculk_grime`) so its `--check` stays
green. Generated art: `tools/gen_assets.py --check` green
(688 files total); jar-derived asset bytes **0**.
`tools/verify_grime.py` independently re-derives the census
from the jar (5+3+1 carried, 0 compat), checks every block
declared with the expected pin-valid template and no `sounds`,
every recipe pattern/result/count/cookingtime equal and
plain-string, the mineable tags against the jar values, the
vanilla-only block types, and the transformed `sculk_grime`
alternatives — exit 0. Carried jar *data* = the 9 recipe files
transformed to the 26.3 shape, the 1 loot table transformed,
and the 5 lang names; the jar's grime blockstate/model JSON
was measured, not carried.

**TDD.** Red first (`unit-red-grime.log`, exit 101): the census
test references `GRIME_NEW_BLOCK_IDS` etc., not found in the
pre-slice runtime. Green after the carry: **18/18** unit tests
(17 prior + `grime_census_matches_the_jar_inventory`), clippy
`-D warnings` clean, fmt clean, all carry/gen/verify checks
green, package built twice byte-identical, `check` + `fits`
(`11cd443 made for`) green (ladder `check-0.1.8.log`,
`CHECK_EXIT:0`). Package **0.1.8**: 525,392 B, SHA-256
`9913a64c35ad23e959b04e4f4ac55ecbf8bf96f95353dc5b9bcbe9c1e97e43d3`
(1256 entries). Scoped
`BUILD_LOCAL=1` for the unit/package/check/fits ladder and the
launcher game build only (remote launcher measured broken in
slice 7: missing libxkbcommon-x11); game legs through
`build-slot.sh e2e` (kept local: `--offscreen` needs a
renderer).

**In game (slot-leased launcher legs).** Main
(`e2e-main-0.1.8.log`, PASS + EXIT:0): slice-1-8 legs green in
the same run (portal, broken frame, gloomslate/sculk/echo/
bloom/dressed/oreline/sculkvariants recipes, temple gleam
0 -> 8, 50 chest-loot stacks). Grime set:
`sculk_grime_brick_stairs 4` crafted from 6
`sculk_grime_bricks` via `ctl screen` (result slot parsed
`deeperdarker:sculk_grime_brick_stairs 4`, bricks 6 -> 0,
stairs 0 -> 4); placed/readback
`deeperdarker:sculk_grime_brick_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]`
at 104 200 103.
- Control (`e2e-control-0.1.8.log`, PASS + EXIT:0): unmodded
  game — `give deeperdarker:sculk_grime_bricks` answered
  `{"error":"unknown item deeperdarker:sculk_grime_bricks"}`.
- SELFTEST=grime (`e2e-selftest-grime-0.1.8.log`, FAIL +
  EXIT:1): asserting the stairs count unchanged fails against
  the real 0 -> 4 craft.
- Gates: `check-slice.py deeperdarker --strict` exit 0;
  `check-e2e-logs.py deeperdarker --strict` exit 0 (28/28 logs ok).
- No screenshot/visual claim is made (headless legs).

Deviations: `sculk_grime` hardness/sounds ride the `dirt`
template (no pin field carries the jar's registered values
separately, slice-2/6 template precedent); slab loot is
simplified self-drop (the jar's double-slab `set_count 2`
condition is not modelled, slice-6/8 slab precedent); the
vanilla `slabs`/`stairs`/`walls` tags are not carried (no
earlier slice carries them; only the jar's mineable tags are
merged). Standing blocked rows unchanged: natural generation
and grime worldgen roles
`blocked(dimension-otherside-code-job)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`, sculk jaw
`blocked(no-sculk-jaw-block-entity)`.

## Slice 10 — glowing vegetation set (0.1.9)

**Changelog 0.1.9.** The glowing vegetation set is carried: 6 new
block declarations (`glowing_flowers`, `glowing_grass`,
`glowing_roots`, `glowing_roots_plant`, `glowing_vines`,
`glowing_vines_plant`) and the `bloom_berries` item, 5 transformed
loot tables (the jar ships none for `glowing_vines`), the
hoe/axe/flowers/climbable tag merges, and generated art. Declared
blocks now 137 of 149 jar blockstates; `sculk_jaw` stays
`blocked(no-sculk-jaw-block-entity)`. The jar carries **0 recipes**
for this family (measured across every recipe subtree, output and
body), so there is nothing to craft — the family is
worldgen/bonemeal-obtained in the jar.

**Inventory first (measured on the 1.4.1 jar, with citations).**
Classes re-measured by `verify_glowingveg.py` (javap signature
listing only, no bytecode bodies read): `GlowingFlowersBlock
extends BushBlock` (FACING), `GlowingGrassBlock extends
BushBlock` (WATERLOGGED), `GlowingRootsBlock` and
`GlowingVinesBlock extend GrowingPlantHeadBlock`
(`getBlocksToGrowWhenBonemealed`), `GlowingRootsPlantBlock
extends GrowingPlantBodyBlock`, `GlowingVinesPlantBlock extends
GrowingPlantBodyBlock` (BERRIES, `useWithoutItem`,
`performBonemeal`); `DDBlocks` registers flowers/grass as
`DeferredBlock<Block>` and the roots/vines pairs as their
dedicated classes. Loot: flowers self-drop; grass shears pool;
roots/roots_plant the alternatives table (shears-or-silk-touch ->
`glowing_roots`, else fortune `table_bonus`
0.33/0.55/0.77/1.0); vines head no table in the jar;
vines_plant a `berries=true` pool dropping `bloom_berries`.
Tags: hoe gains the jar's 5 members (not grass), axe gains
grass, block+item `flowers` gain `glowing_flowers` (the jar's
whole value list), `climbable` gains the jar's 6 values.
`inside_step_sound_blocks` and `sword_efficient` are
recorded-not-carried: their jar value lists also name the
undeclared `ice_lily`/`gloomy_grass` blocks, so those families
stay incomplete until those slices.

**Behaviour verdict (pin surface grepped before carrying).**
Growth, bonemeal and berry-pick are pin-implemented behaviour
classes (`Class::GrowingPlantHead` random tick in
`crates/horizon-world/src/level/tick.rs`, bonemeal kinds in
`level/bonemeal.rs`, cave-vine berry pick in
`level/interact.rs`), and content blocks take their template's
behaviour class (the crop-on-wheat-template precedent), so the
roots/vines pairs ride the `weeping_vines`/`cave_vines`
templates like slice 2's sculk tendrils/vines — proven in game
below, not faked. Climb resolves through the carried
`climbable` tag (`crates/horizon-world/src/climbing.rs`).
Light: the declaration schema supports a `"light"` override,
but the jar's levels for these blocks live only in its
registration code — no jar data file carries them and bytecode
bodies are not read — so the blocks carry their templates'
emission (0) and the levels are
`blocked(no-measured-light-level)`; no value is guessed. The
jar's `deeperdarker:glowing_roots` and `deeperdarker:vine`
configured-feature types are custom Java feature classes with
no pin registration surface; their roles ride the standing
`blocked(dimension-otherside-code-job)` row.

**Per-recipe verdicts.** Jar recipes naming any of the 6 ids or
outputting `bloom_berries`: **0** (every `recipe/**` file walked,
compatibility subtrees included) — nothing carried, nothing
recorded-not-carried on the recipe axis.

**Carry shape + schema validation.** `tools/carry_glowingveg.py`
(reproducible, `--check` green: 18 files) validates every
declaration against the pin before writing: templates must be
vanilla blocks in the prepared 26.3 facts with an item where
`item=true`, only closed-schema fields are emitted
(`template`, `item`, `properties`), and **no `sounds` field is
emitted** (slice-3 lesson). Templates: `minecraft:pink_petals`
for `glowing_flowers` (BushBlock+FACING ground flower),
`minecraft:hanging_roots` for `glowing_grass` (the bush template
whose state set is exactly `{waterlogged}`),
`minecraft:weeping_vines`/`weeping_vines_plant` for the roots
pair, `minecraft:cave_vines`/`cave_vines_plant` for the vines
pair (slice-2 precedents); plant forms carry `item=false`.
`bloom_berries` is a plain `minecraft:stick`-template item.
Loot is the jar tables transformed to the 26.3 shape (slices
7–9 transform discipline; prepared-vanilla `weeping_vines` /
`cave_vines_plant` / `seagrass` anchors re-checked in the
carry). Generated art: `tools/gen_assets.py --check` green
(721 files total); jar-derived asset bytes **0**.
`tools/verify_glowingveg.py` independently re-derives the
census from the jar (6 blocks, item, 0 recipes, loot shapes,
tags, class/DDBlocks signatures, template emission 0) — exit 0.
Carried jar *data* = the 5 loot tables transformed, the tag
values, and the 7 lang names (6 blocks + `bloom_berries`); the
jar's vegetation blockstate/model JSON was measured, not
carried.

**TDD.** Red first (`unit-red-glowingveg.log`, exit 101): the
census test references `GLOWINGVEG_NEW_BLOCK_IDS` etc., not
found in the pre-slice runtime (12 errors). Green after the
carry: **19/19** unit tests (18 prior +
`glowingveg_census_matches_the_jar_inventory`), clippy
`-D warnings` clean, fmt clean, all carry/gen/verify checks
green, package built twice byte-identical, `check` + `fits`
(`11cd443 made for`) green (ladder `check-0.1.9.log`,
`CHECK_EXIT:0`). Package **0.1.9**: 539,387 B, SHA-256
`f50bc30bf2ab8ede2bae1900ff885a13b96273dfbd20cfad477e22130c5d7384`
(1304 entries).

**In game (slot-leased launcher legs, on the delivered
0.1.9 bytes).** Main (`e2e-main-0.1.9.log`, PASS + EXIT:0):
slice-1-9 legs green in the same run (portal, broken frame,
gloomslate/sculk/echo/bloom/dressed/oreline/sculkvariants/
grime recipes, temple gleam 0 -> 8, 55 chest-loot stacks).
Glowingveg set, six forms placed/readback parsed:
`deeperdarker:glowing_flowers[facing=north,flower_amount=1]` at
105 200 100, `glowing_grass[waterlogged=false]` at 106 200 100,
`glowing_roots[age=0]` at 107 200 100 and as the plant-rig head
at 108 201 100, `glowing_roots_plant` at 108 200 100,
`glowing_vines[age=0,berries=false]` at 109 200 100 and as the
plant-rig head at 110 201 100, `glowing_vines_plant[berries=false]`
at 110 200 100. Berry pick: the plant set explicitly to
`berries=true` (readback asserted, so the pick is not vacuous),
empty-hand interact cleared it to `berries=false` and delivered
a berry item (parsed inventory: `minecraft:glow_berries` 0 -> 1,
`deeperdarker:bloom_berries` 0 -> 0 — see deviations). Growth
differential: a `glowing_vines` head under a stone ceiling at
112 203 100 stayed `minecraft:air` below after 60t at
`random_tick_speed 0`, then grew at speed 1000 (new head
`glowing_vines[age=1,berries=true]` at 112 202 100, body
`glowing_vines_plant` at 112 203 100, parsed).
- Control (`e2e-control-0.1.9.log`, PASS + EXIT:0): unmodded
  game — `give deeperdarker:glowing_vines` answered
  `{"error":"unknown item deeperdarker:glowing_vines"}`.
- SELFTEST=glowingveg (`e2e-selftest-glowingveg-0.1.9.log`,
  FAIL + EXIT:1): asserting the growth-column plant count 0
  fails against the real count 1.
- Diagnostics (`diag-glowing-0.1.9.log`,
  `diag-glowing2-0.1.9.log`, exit 0): the harness-defect probes
  behind the `probe()` bare-id fix and the explicit
  `berries=true` pick setup; superseded by the main leg above.
- No screenshot/visual claim is made (no rendered output
  inspected; parsed `ctl block`/inventory replies only).

Deviations: `glowing_flowers` rides `pink_petals`, so its
extra `flower_amount` state rides along (the jar's FACING-only
state set is not separately expressible); `glowing_grass`
rides `hanging_roots`, so the template's hang-from-ceiling
survival side rides along (jar: BushBlock+WATERLOGGED);
`glowing_vines` head gains the `cave_vines` template's
`berries` state (the jar head has none — berries live on the
plant body upstream); the berry pick delivers
`minecraft:glow_berries` (the template class's item), not
`bloom_berries`, which is carried as the `berries=true` loot
item. Standing blocked rows unchanged: natural generation and
glowing-vegetation worldgen roles
`blocked(dimension-otherside-code-job)`, glowing light levels
`blocked(no-measured-light-level)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`, sculk jaw
`blocked(no-sculk-jaw-block-entity)`.

## Slice 11 — lite-block pair + `lite` item (0.1.10)

**Changelog 0.1.10.** The lite-block pair is carried: 2 new block
declarations (`lite_block`, `bordered_lite_block`) and the `lite`
item, the jar's 3 recipes for them, 2 transformed self-drop loot
tables, the pickaxe tag merge (`bordered_lite_block` only), and
generated art. Declared blocks now 139 of 149 jar blockstates;
`sculk_jaw` stays `blocked(no-sculk-jaw-block-entity)`. The
slice-7 deviation is also retired: `enriched_gloomslate_bricks`
loot is now the jar table transformed (cobbled_gloomslate plus a
weight-1-in-5 `lite` drop), which slice 7 could not carry because
`lite` was undeclared then.

**Inventory first (measured on the 1.4.1 jar, with citations).**
Both blockstates are `""`-variant forms on `cube_all` models.
`DDBlocks` registers `LITE_BLOCK`/`BORDERED_LITE_BLOCK` as
`DeferredBlock<Block>` and `DDItems` registers `LITE` as
`DeferredItem<Item>` (javap signature listing in
`verify_liteblocks.py`; 0 classes named `*Lite*` in the jar) — so
`lite` is a declared jar item with an `item/generated` model, a
`textures/item/lite.png` texture and lang "Lite", and it is
registered this slice (stick template, slice-10 item precedent).
Loot: both blocks' jar tables are `survives_explosion` self-drops.
Tags: the jar pickaxe tag names `bordered_lite_block` only;
`lite_block` is absent (jar-exact, preserved). Lang names for all
three carried. The jar's three recipe-unlock advancements are not
carried, like every earlier slice's.

**Behaviour verdict (jar classes measured before carrying).** No
dedicated lite class exists (0 `*Lite*` classes; plain vanilla
`Block`/`Item` registrations above): no tick, use or interaction
behaviour attaches to any of the three ids, so there is nothing
to fake and no new blocked symbol for behaviour. Light: the
blocks carry the `minecraft:deepslate` template (emission 0, the
gloomslate-family cube base slices 2/6 use) and no `light`
override — the jar's levels live only in its registration code
and bytecode bodies are not read, so the levels stay
`blocked(no-measured-light-level)` (slice-10 precedent). The
`axis=y` state in readbacks rides the deepslate template, as
slice 1's gloomslate readback does.

**Per-recipe verdicts.** Exactly 3 jar recipes name a lite id
across every recipe subtree (compatibility subtrees included):
shaped `lite_block` (2x2 `lite` -> 1) **carried**, shapeless
`lite` (1 `lite_block` -> 4 `lite`) **carried**, shaped
`bordered_lite_block` (4 `gloomslate` cross around 1 `lite_block`
-> 1) **carried** — all plain-string 26.3 shape (prepared
`acacia_button` shapeless anchor re-checked). Nothing is
recorded-not-carried on the recipe axis.

**Carry shape + schema validation.** `tools/carry_liteblocks.py`
(reproducible, `--check` green: 11 files) validates every
declaration against the pin before writing: templates must be
vanilla blocks in the prepared 26.3 facts with an item and
emission 0, only closed-schema fields are emitted (`template`,
`item`, `properties`), and **no `sounds` field is emitted**
(slice-3 lesson). It also emits the transformed
`enriched_gloomslate_bricks` loot; `carry_oreline.py` was updated
to emit the identical bytes for that file (kind `ore`), and
`verify_oreline.py` now asserts the transformed shape instead of
the slice-7 self-drop, so both generators' `--check`s stay green.
Generated art: `tools/gen_assets.py --check` green (734 files
total); jar-derived asset bytes **0**.
`tools/verify_liteblocks.py` independently re-derives the census
from the jar (2 blocks, `lite` item census, exactly 3 recipes in
all subtrees pattern/result-equal, loot shapes incl. enriched,
pickaxe tag per jar, plain Block/Item registrations, no light
override) — exit 0. Carried jar *data* = the 3 recipe files
transformed to the 26.3 shape, the 3 loot tables transformed, the
pickaxe tag value, and the 3 lang names; the jar's lite
blockstate/model JSON was measured, not carried.

**TDD.** Red first (`unit-red-liteblocks.log`, exit 101,
forwarded to the remote runner): the census test references
`LITEBLOCKS_NEW_BLOCK_IDS` etc., not found in the pre-slice
runtime (7 errors). Green after the carry: **20/20** unit tests
(19 prior + `liteblocks_census_matches_the_jar_inventory`),
clippy `-D warnings` clean, fmt clean (one wrapped assert line
caught and fixed mid-slice), all carry/gen/verify checks green,
package built twice byte-identical, `check` + `fits`
(`11cd443 made for`) green (ladder `check-0.1.10.log`,
`CHECK_EXIT:0`). Package **0.1.10**: 545,895 B, SHA-256
`40308c5dcb6e396bb8fe27896d181d513a8be3fd4f10682d6b86ca80b0d1db29`
(1325 entries).

**Build-local honesty.** The ladder was first run forwarded
(no `BUILD_LOCAL`): the remote runner now has `.horizon/sdk`
synced and `cargo test` passed 20/20 there, but the carry scripts
need the jar (absent from the remote sync) and `gen_assets`
PNG bytes differ under the remote zlib, so that attempt ended
`CHECK_EXIT:1` (`check-0.1.10-forwarded.log`). The launcher
build was likewise tried forwarded once: it now gets past the
old `libxkbcommon-x11` failure (SDK channel seeded, mod tools
kept) and stops at missing ALSA/libudev development files on the
remote box (exit 10, `gamebuild-0.1.10-forwarded.log`). The
delivered ladder and game build therefore ran with scoped
`BUILD_LOCAL=1` exactly as slices 8–10 (unit/clippy/fmt/package/
check/fits + launcher `--rebuild`); the e2e legs ran local
through `build-slot.sh` step `e2e` (`--offscreen` needs a
renderer, so the slot runner keeps them local). One game-build
attempt also timed out on the slot queue (exit 75 after 120 min
waiting) and was re-issued with `BUILD_WAIT_MAX=21600`, as the
slot contract prescribes.

**In game (slot-leased launcher legs, on the delivered
0.1.10 bytes).** Main (`e2e-main-0.1.10.log`, PASS + EXIT:0):
slice-1-10 legs green in the same run (portal, broken frame,
gloomslate/sculk/echo/bloom/dressed/oreline/sculkvariants/
grime/glowingveg recipes and rigs, temple gleam 0 -> 8, 44
chest-loot stacks). Liteblocks set: readbacks parsed
`deeperdarker:lite_block[axis=y]` at 111 200 102 and
`deeperdarker:bordered_lite_block[axis=y]` at 112 200 102;
crafts via `ctl screen` — 4 `lite` -> `lite_block 1`
(lite 4 -> 0, lite_block 0 -> 1), 1 `lite_block` -> `lite 4`
(lite_block 2 -> 1 after the give stacked, lite 0 -> 4),
bordered cross -> `bordered_lite_block 1` (gloomslate 4 -> 0,
lite_block 2 -> 1, bordered 0 -> 1, grid slots parsed). Enriched
mining: placed `enriched_gloomslate_bricks` at 111 200 103,
teleported beside it while creative (measured: `ctl tp` in
survival answers `ok:true` but does not move the player), then
mined in survival with an iron pickaxe — break reply carries
`"drops":{"deeperdarker:cobbled_gloomslate":1}` and
`"picked_up":{"deeperdarker:cobbled_gloomslate":1}`, cobbled
0 -> 1, enriched count 0, cell reads `minecraft:air`. The
weight-1-in-5 `lite` pool rolled empty this run (lite=0 echoed,
not asserted — it is stochastic; the cobbled pool is the
guaranteed leg and the pre-slice-11 self-drop would have dropped
`enriched_gloomslate_bricks` itself and failed both assertions).
- Control (`e2e-control-0.1.10.log`, PASS + EXIT:0): unmodded
  game — `give deeperdarker:lite_block` answered
  `{"error":"unknown item deeperdarker:lite_block"}`.
- SELFTEST=liteblocks (`e2e-selftest-liteblocks-0.1.10.log`,
  FAIL + EXIT:1): asserting the lite_block count unchanged fails
  against the real 0 -> 1 craft.
- Harness flakes seen and re-run green, both pre-existing
  slice-4/10 legs: one main attempt lost the berry-pick item
  observation (state cleared, no berry parsed) and one selftest
  attempt lost `echo_leaves` to decay before readback; the
  delivered legs above passed on re-run with no harness change.
- One main attempt was also SIGTERM'd by a server restart at
  phase 6 (EXIT:130, not recorded as evidence); its phase-4k
  segment had already proved the mining fix above.
- No screenshot/visual claim is made (no rendered output
  inspected; parsed `ctl` replies only).

Deviations: both blocks ride the `deepslate` template, so its
`axis` state and hardness/sounds ride along (jar: plain Block
registrations; lite light levels
`blocked(no-measured-light-level)`); `lite_block` keeps the
jar's pickaxe-tag absence while riding a pickaxe-family template
(tag data is jar-exact; template tool behaviour is not separately
modelled); the enriched `lite` pool is stochastic in game and
was echoed, not asserted. Standing blocked rows unchanged:
natural generation and worldgen roles
`blocked(dimension-otherside-code-job)`, glowing light levels
`blocked(no-measured-light-level)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`, sculk jaw
`blocked(no-sculk-jaw-block-entity)`.

## Slice 12 — gloomy_sculk + soundproof_glass (0.1.11)

**Changelog 0.1.11.** Two more blocks from the remaining-10 row
are carried: `gloomy_sculk` (`minecraft:sculk` template) and
`soundproof_glass` (`minecraft:glass` template), the jar's 1
shaped soundproof recipe, 2 transformed loot tables, the hoe /
impermeable / occludes_vibration_signals / c:glass_blocks tag
merges, and generated art. Declared blocks now 141 of 149 jar
blockstates (8 remain); `sculk_jaw` stays
`blocked(no-sculk-jaw-block-entity)`.

**Inventory first (measured on the 1.4.1 jar, with citations;
full walk in `census-gloomglass-0.1.11.log`).** Both
blockstates are `""`-variant forms. `gloomy_sculk`: model
`minecraft:block/cube_all`, item model the block model, lang
"Gloomy Sculk". `soundproof_glass`: model `cube_all` with
`render_type: minecraft:translucent`, lang "Soundproof Glass".
`DDBlocks` registers both as `DeferredBlock<Block>` (javap
Signature attribute confirms the generic); no class named
`*Soundproof*` exists. A dedicated `GloomySculkBlock` class
does exist (`extends SculkBlock`, implements
`BonemealableBlock` + `SculkBehaviour`, `performBonemeal`
present in the signature listing), but no `DDBlocks`
registration signature names it — whether the registration
instantiates it cannot be settled from signatures alone, and
bytecode bodies are not read (campaign rule). Loot:
`gloomy_sculk` is a single silk-touch-gated self-drop pool
with **no else pool** (byte-shape identical to prepared
vanilla `sculk.json`); `soundproof_glass` is a
`survives_explosion` self-drop. Tags: jar hoe tag values
include `gloomy_sculk`; jar `impermeable`,
`occludes_vibration_signals` and `c:glass_blocks` (block and
item) value lists are each exactly `[soundproof_glass]`; the
jar's five deeperdarker worldgen tags naming `gloomy_sculk`
(gloomslate_replaceable, gloomy_sculk_replaceable,
otherside_carver_replaceables, overcast_column_base,
overcast_column_replaceable) ride the standing
`blocked(dimension-otherside-code-job)` row (slice-9
precedent), not carried.

**Correction to the slice-11 census line.** Slice 11's
next-slice note said both blocks have "one jar recipe each".
The slice-12 walk (every `recipe/**` file, compatibility
subtrees included) measures: `soundproof_glass` exactly 1
shaped recipe; `gloomy_sculk` **no crafting recipe at all** —
its only recipe-subtree hit is
`compatibility/pneumaticcraft/block_heat_properties/
deeperdarker/gloomy_geyser.json`
(`pneumaticcraft:heat_properties`, cold transform of the
undeclared `gloomy_geyser`). The artifact wins over the note.

**Behaviour verdicts (pin surfaces grepped before carrying).**
Both blocks ride their templates' behaviour classes
(slice-10 precedent): `minecraft:sculk` is `SculkBlock` +
`SculkBehaviour` in the pin's block-behaviours facts (the
slice-5 `blooming_sculk_stone` precedent), `minecraft:glass`
is `TransparentBlock`/`HalfTransparentBlock`, matching the
jar's translucent `cube_all` model. `GloomySculkBlock`'s
custom bonemeal spread (`performBonemeal` signature) has no
pin expression and is not claimed:
`blocked(no-gloomy-sculk-bonemeal-spread)`. Light: both
blocks' jar levels live only in registration code, so both
carry template emission 0 with no `light` override:
`blocked(no-measured-light-level)` (slice-10/11 precedent).
Soundproof's functional identity rides the carried tags,
which the pin reads: `minecraft:impermeable`
(`animate_tick.rs` `by_state("minecraft:impermeable")`),
`minecraft:occludes_vibration_signals` (`sculk.rs`
`sculk_prepare` tag table, `warden.rs`). The `c:glass_blocks`
pair is carried as jar data (0 pin hits for that id — no
in-pin claim made; no in-game vibration leg is asserted, the
tags are pinned by `verify_gloomglass.py`).

**Per-recipe verdicts.** Shaped `soundproof_glass`
(4 `soul_dust` cross around 1 `glass` -> 2, category
`building`) **carried** (plain-string 26.3 shape; prepared
`lantern.json` anchor re-checked). `gloomy_sculk`
pneumaticcraft heat-properties entry **recorded-not-carried**
(`blocked(pneumaticcraft:heat_properties)`; 0 grep hits for
that type over the pin crates and SDK api-source, and its
input block `gloomy_geyser` is undeclared — emitting it would
ship dead data, the slice-6/7 compat precedent). The jar's
soundproof recipe-unlock advancement is not carried, like
every earlier slice's.

**Carry shape + schema validation.** `tools/carry_gloomglass.py`
(reproducible, `--check` green: 11 files) validates every
declaration against the pin before writing: templates must be
vanilla blocks in the prepared 26.3 facts with an item and
emission 0, only closed-schema fields are emitted
(`template`, `item`, `properties`), and **no `sounds` field is
emitted** (slice-3 lesson). Loader anchors re-checked in the
carry: prepared `lantern` (shaped plain-string), `sculk`
(can_silk_touch string condition), `tinted_glass`
(survives_explosion object). Hoe merge is preserve-and-append
(`carry_echo.py`/`carry_glowingveg.py` discipline, both
`--check`s stay green). Generated art:
`tools/gen_assets.py --check` green (744 files total);
jar-derived asset bytes **0** (the soundproof model uses the
prepared-vanilla `force_translucent` texture shape with its
own generated texture). `tools/verify_gloomglass.py`
independently re-derives the census from the jar (2 blocks,
recipe census incl. the compat file, loot shapes, tag values,
javap signatures, 141/149 declared, sculk_jaw undeclared) —
exit 0. Carried jar *data* = the 1 recipe file transformed,
the 2 loot tables transformed, the tag values, and the 2 lang
names; the jar's blockstate/model JSON was measured, not
carried.

**TDD.** Red first (`unit-red-gloomglass.log`, exit 101): the
census test references `GLOOMGLASS_NEW_BLOCK_IDS` etc., not
found in the pre-slice runtime (7 E0425 errors). Green after
the carry: **21/21** unit tests (20 prior +
`gloomglass_census_matches_the_jar_inventory`), clippy
`-D warnings` clean, fmt clean (one wrapped const caught by
`fmt --check` and fixed via a slot `cargo fmt` mid-slice; the
first ladder attempt ended `CHECK_EXIT:1` on that diff alone,
`check-0.1.11.log` final run `CHECK_EXIT:0`), all
carry/gen/verify checks green, package built twice
byte-identical, `check` + `fits` (`11cd443 made for`) green.
Package **0.1.11**: 551,815 B, SHA-256
`47710ee6d27284704b403f62a27b21552548ff90001dd9ef90c1e4f811755cdd`
(1344 entries).

**Build-local honesty.** Scoped `BUILD_LOCAL=1` for the
delivered ladder + launcher `--rebuild` exactly as slices
8–11 (unit/clippy/fmt/package/check/fits + launcher rebuild);
the brief's forwarded-leg precedents stand measured from
slice 11 (unit remote passed; carries fail remote, jar absent
+ PNG zlib mismatch; launcher forwarded stops at
ALSA/libudev) and were not re-attempted. The first e2e
attempt without `BUILD_LOCAL` forwarded to the remote runner
and died on relative paths (`EXIT:127`, remote
`/home/deepseek/atm10` tree); re-issued with scoped
`BUILD_LOCAL=1` the slot runner keeps the `--offscreen` legs
local (renderer), as slices 8–11.

**In game (slot-leased launcher legs, on the delivered
0.1.11 bytes).** Main (`e2e-main-0.1.11.log`, PASS + EXIT:0):
slice-1-11 legs green in the same run (portal, broken frame,
gloomslate/sculk/echo/bloom/dressed/oreline/sculkvariants/
grime/glowingveg/liteblocks recipes and rigs, temple gleam
0 -> 8, 34 chest-loot stacks). Gloomglass set (phase 4l):
readbacks parsed `deeperdarker:gloomy_sculk` at 105 200 102
and `deeperdarker:soundproof_glass` at 106 200 103 (both
`""` states, no properties, as the jar blockstates declare);
craft via `ctl screen` — grid slots parsed (101/103/105/107
soul_dust, 104 glass), result slot
`deeperdarker:soundproof_glass 2`, soul_dust 4 -> 0, glass
1 -> 0, soundproof 0 -> 2. Mining legs in survival with an
iron hoe: gloomy_sculk break reply carries `"drops":{}`
(parsed) and the gloomy count stays 0 after walking onto the
cell — its jar table has no else pool, so nothing drops
without silk touch (a simplified self-drop would have
delivered 1 and failed); the cell reads `minecraft:air`.
Soundproof break reply carries
`"drops":{"deeperdarker:soundproof_glass":1}` /
`"picked_up":{...:1}`, count 0 -> 1, cell air.
- Control (`e2e-control-0.1.11.log`, PASS + EXIT:0): unmodded
  game — `give deeperdarker:gloomy_sculk` answered
  `{"error":"unknown item deeperdarker:gloomy_sculk"}` (and
  soundproof_glass likewise).
- SELFTEST=gloomglass (`e2e-selftest-gloomglass-0.1.11.log`,
  FAIL + EXIT:1): asserting the soundproof count unchanged
  fails against the real 0 -> 2 craft.
- Harness fixes this slice (assertions unchanged): the
  slice-11 enriched-mining leg failed twice before 4l was
  reached — the drop scattered to x=112.4, out of standing
  pickup range from x=110 (`on_ground` parsed, count stayed
  0) — so that leg (and preemptively the soundproof leg, and
  the gloomy zero-count leg) now console-tps onto the cell
  and retries/reads the same assertion. One selftest attempt
  also lost the pre-existing slice-10 berry-pick observation
  (state cleared, no berry parsed; slice-11 flake precedent)
  and was re-run green to the 4l inversion.
- No screenshot/visual claim is made (no rendered output
  inspected; parsed `ctl` replies only).

Deviations: both blocks ride their templates' hardness/
sounds/state (jar registration properties unread — signatures
only); `gloomy_sculk` gets the sculk template's class
behaviour whether or not its registration instantiates
`GloomySculkBlock`, and the custom bonemeal spread is blocked
as recorded; `soundproof_glass` passes light like vanilla
glass (`skylight_down`) while its vibration/impermeable
identity rides the carried tags. Standing blocked rows
unchanged: natural generation and worldgen roles
`blocked(dimension-otherside-code-job)`, glowing/lite light
levels `blocked(no-measured-light-level)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`, sculk jaw
`blocked(no-sculk-jaw-block-entity)`.

## Slice 13 — gloomy_grass + ice_lily (0.1.12)

**Changelog 0.1.12.** Two more blocks from the remaining-8
row are carried: `gloomy_grass` (`minecraft:short_grass`
template) and `ice_lily` (`minecraft:lily_pad` template plus
its own `has_flower` boolean state property), 2 transformed
loot tables, the mineable/axe merge, and the completion of
the `inside_step_sound_blocks` and `sword_efficient` tag
families slice 10 recorded not-carried. Declared blocks now
143 of 149 jar blockstates (6 remain); `sculk_jaw` stays
`blocked(no-sculk-jaw-block-entity)`. The jar carries **0
recipes** for either block (measured across every recipe
subtree), so there is nothing to craft.

**Inventory first (measured on the 1.4.1 jar, with citations;
full walk in `census-grasslily-0.1.12.log`).** `gloomy_grass`:
`""`-variant blockstate, `cross` model with
`render_type: minecraft:cutout`, lang "Gloomy Grass".
`ice_lily`: `has_flower=false/true` blockstate variants (pad
model / pad+flower model), lang "Ice Lily". `DDBlocks`
registers both as `DeferredBlock<Block>` (javap Signature).
Dedicated classes: `GloomyGrassBlock extends BushBlock`
(`canSurvive`, `mayPlaceOn`, `getShape` over a static `SHAPE`;
no state-property fields) and `IceLilyBlock extends BushBlock`
(static `BooleanProperty HAS_FLOWER`, `useItemOn`,
`entityInside`, `getStateForPlacement`, `mayPlaceOn`,
`canSurvive`, state-dependent `getShape`/`getCollisionShape`
over `LILY_PAD`/`FLOWER` shapes). Loot: gloomy_grass one
shears-gated pool dropping itself, no else pool; ice_lily a
`survives_explosion` self-drop. Tags: jar mineable/axe values
include both ids; jar `inside_step_sound_blocks` is exactly
`[glowing_flowers, ice_lily]` and jar `sword_efficient` is
exactly `[glowing_grass, glowing_flowers, gloomy_grass,
ice_lily]` — every member declared after this slice, so
slice 10's recorded-not-carried verdicts for both families
are retired (their port files equal the jar lists whole;
`verify_glowingveg.py` now asserts the carried shape, the
slice-11 oreline precedent). Recorded-not-carried:
`createaddition:plants` (item) names `gloomy_grass` in
another mod's compat namespace and also names the
still-undeclared `gloomy_cactus` (slice-6/7 compat
precedent); no port file ships for it.

**Behaviour verdicts (pin surfaces grepped before carrying).**
Templates: `gloomy_grass` rides `short_grass` (TallGrassBlock
cross grass whose state set is empty, exactly the jar's `""`
form; its shears-only loot is the jar table's shape).
`ice_lily` rides `lily_pad` (LilyPadBlock flat pad base) plus
the pin's own-property channel: `state_properties`
(`content.rs`: "State properties of its own, which its
template does not have") declaring `has_flower` boolean —
a prepared-facts grep shows no vanilla block carries a
`has_flower` property (1286 defaults walked), so the own
property is the only route to the jar-exact
`has_flower=false/true` forms, and it is proven in game
below. The `cave_vines_plant` template (single `berries`
boolean) was rejected: its facts item is `minecraft:air`, so
it cannot carry `item=true`. Deviations: template shapes,
hardness and sounds ride both declarations (the jar's custom
shape values live in unread registration bytecode); ice_lily's
placement form rides the template default over the own
property's false-first order (jar `getStateForPlacement` body
unread). Blocked pieces: both jar classes override
`mayPlaceOn` — the custom soils stay
`blocked(no-gloomy-grass-placement-soil)` /
`blocked(no-ice-lily-placement-soil)` while the template
soils ride; `IceLilyBlock.useItemOn` / `entityInside`
(signature presence only, bodies unread) stay
`blocked(no-ice-lily-use-item-on)` /
`blocked(no-ice-lily-entity-inside)` with no pin expression
claimed; light levels for both stay
`blocked(no-measured-light-level)` (registration code only;
templates' emission 0, slices 10–12 precedent re-derived).
`inside_step_sound_blocks` is read by the pin
(`motion.rs` `by_state("minecraft:inside_step_sound_blocks")`),
so ice_lily's step-sound identity rides the carried tag;
`sword_efficient` is carried as jar data (no in-pin claim
asserted in game).

**Per-recipe verdicts.** Jar recipes naming either id across
every `recipe/**` file (compatibility subtrees included):
**0** — nothing carried, nothing recorded-not-carried on the
recipe axis. The 0-recipe census is re-derived by
`verify_grasslily.py` on every ladder run.

**Carry shape + schema validation.**
`tools/carry_grasslily.py` (reproducible, `--check` green: 8
files) validates every declaration against the pin before
writing: templates must be vanilla blocks in the prepared
26.3 facts with an item and emission 0, only closed-schema
fields are emitted (`template`, `item`, `properties`,
`state_properties`), and **no `sounds` field is emitted**
(slice-3 lesson). Loader anchors re-checked in the carry:
prepared `seagrass` (can_shear string condition),
`tinted_glass` (survives_explosion object). Axe merge is
preserve-and-append (`carry_echo.py`/`carry_glowingveg.py`
discipline, both `--check`s stay green). Generated art:
`tools/gen_assets.py --check` green (756 files total);
jar-derived asset bytes **0** (gloomy_grass a generated
cross; ice_lily a generated pad model with a pad+flower form
selected by `has_flower`). `tools/verify_grasslily.py`
independently re-derives the census from the jar (2 blocks,
templates + own property, 0 recipes, loot shapes, tag
completions, javap signatures, no vanilla `has_flower`,
143/149 declared, sculk_jaw undeclared) — exit 0. Carried jar
*data* = the 2 loot tables transformed, the tag values, and
the 2 lang names; the jar's blockstate/model JSON was
measured, not carried.

**TDD.** Red first (`unit-red-grasslily.log`, exit 101): the
census test references `GRASSLILY_NEW_BLOCK_IDS` etc., not
found in the pre-slice runtime (7 E0425 errors). Green after
the carry: **22/22** unit tests (21 prior +
`grasslily_census_matches_the_jar_inventory`), clippy
`-D warnings` clean, fmt clean, all carry/gen/verify checks
green (the first ladder attempt ended `CHECK_EXIT:1` on the
two predecessor verifiers pinning slice-10/12 verdicts —
`verify_glowingveg.py`'s recorded-not-carried assertion and
`verify_gloomglass.py`'s 141 count — updated to the slice-13
facts, the slice-11 oreline precedent), package built twice
byte-identical, `check` + `fits` (`11cd443 made for`) green.
Package **0.1.12**: 557,784 B, SHA-256
`34d5b71a994d0567f24d9c832bbed1409304523f93d56320d5f6bf8d9ca8d3db`
(1362 entries).

**Build-local honesty.** Scoped `BUILD_LOCAL=1` for the
delivered ladder + launcher `--rebuild` exactly as slices
8–12 (unit/clippy/fmt/package/check/fits + launcher rebuild);
the brief's forwarded-leg precedents stand measured from
slice 11 (unit remote passed; carries fail remote — jar
absent + PNG zlib mismatch; launcher forwarded stops at
ALSA/libudev) and were not re-attempted. The e2e legs ran
local through `build-slot.sh e2e` (`--offscreen` needs a
renderer, so the slot runner keeps them local).

**In game (slot-leased launcher legs, on the delivered
0.1.12 bytes).** Main (`e2e-main-0.1.12.log`, PASS + EXIT:0):
slice-1-12 legs green in the same run (portal, broken frame,
gloomslate/sculk/echo/bloom/dressed/oreline/sculkvariants/
grime/glowingveg/liteblocks/gloomglass recipes and rigs,
temple gleam 0 -> 8, 40 chest-loot stacks). Grasslily set
(phase 4m): readbacks parsed `deeperdarker:gloomy_grass`
(no properties, the jar `""` form) at 113 200 102/103,
`deeperdarker:ice_lily[has_flower=false]` as the bare
placement at 114 200 102 and `ice_lily[has_flower=true]` set
explicitly at 114 200 103 — both jar forms proven, the
default being the pin's false-first own property. Mining
legs in survival: gloomy_grass by hand — break reply carries
`"drops":{}` (parsed), count stays 0 after teleports onto
the cell, cell `minecraft:air` (its jar table is shears-gated
with no else pool; a simplified self-drop would have
delivered 1 and failed); with iron shears (`minecraft:shears`)
the break reply carries
`"drops":{"deeperdarker:gloomy_grass":1}` /
`"picked_up":{...:1}` (shears damage 1 parsed), count 0 ->
1; ice_lily with an iron axe — break reply carries
`"drops":{"deeperdarker:ice_lily":1}` (item on ground parsed
at the cell), count 0 -> 1 after the console-tp pickup, cell
air. 0 jar recipes, so no craft leg (census verdict above).
- Control (`e2e-control-0.1.12.log`, PASS + EXIT:0): unmodded
  game — `give deeperdarker:gloomy_grass` answered
  `{"error":"unknown item deeperdarker:gloomy_grass"}` (and
  ice_lily likewise).
- SELFTEST=grasslily (`e2e-selftest-grasslily-0.1.12.log`,
  FAIL + EXIT:1): asserting the ice_lily count unchanged
  fails against the real 0 -> 1 mining drop.
- Harness fixes this slice (assertions unchanged): the
  slice-10 berry-pick flake recurred on the first attempt
  (state cleared, no berry item parsed; slices 11/12
  precedent) and passed on re-run; console-tp-beside-cell
  break retries added to the three new mining legs (`ctl tp`
  in survival measured not landing beside: "8.1 blocks away,
  out of reach"); one attempt died silently on
  `minecraft:iron_shears`, which does not exist (the vanilla
  id is `minecraft:shears`) — the give failed under the
  script's stderr redirect and `set -e` ended the run; the
  id was corrected and the leg then passed with the shears'
  damage parsed.
- No screenshot/visual claim is made (no rendered output
  inspected; parsed `ctl` replies only).

Deviations: template hardness/sounds/shapes ride both
declarations; gloomy_grass rides the short_grass template's
TallGrassBlock class behaviour (its jar class has no
bonemeal signature; the custom placement soil is blocked as
recorded); ice_lily's two forms share the lily_pad template
shape (the jar's per-form `LILY_PAD`/`FLOWER` shape values
are unmeasured signature names); ice_lily's placement form
rides the pin's false-first default over the own property.
Standing blocked rows unchanged: natural generation and
worldgen roles `blocked(dimension-otherside-code-job)`,
glowing/lite/gloomglass light levels
`blocked(no-measured-light-level)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`, sculk jaw
`blocked(no-sculk-jaw-block-entity)`.

## Slice 14 — gloomy_cactus + lily_flower (0.1.13)

**Changelog 0.1.13.** Two more blocks from the remaining-6
row are carried: `gloomy_cactus` (`minecraft:cactus`
template) and `lily_flower` (`minecraft:poppy` template plus
its own `waterlogged` boolean state property), 2 transformed
loot tables, the small_flowers tag pair, and the jar's one
recipe for the pair. Declared blocks now 145 of 149 jar
blockstates (4 remain); `sculk_jaw` stays
`blocked(no-sculk-jaw-block-entity)`.

**Inventory first (measured on the 1.4.1 jar, with citations;
full walk in `census-cactusflower-0.1.13.log`).** Both
blockstates are `""`-variant forms: `gloomy_cactus` model is
the jar's custom 14-high cutout column (`parent: block/block`
with side/top textures); `lily_flower` model is
`minecraft:block/cross` cutout, its item model a generated
item on the block texture. Lang names: "Gloomy Cactus"
(block only), "Lily Flower" (block and item). `DDBlocks`
registers both as `DeferredBlock<Block>` (javap Signature);
`DDItems` registers `LILY_FLOWER` as `DeferredItem<Item>`.
Dedicated classes: `GloomyCactusBlock extends CactusBlock`
(`canSurvive`, `getCollisionShape`/`getShape` over static
`COLLISION_SHAPE`/`OUTLINE_SHAPE`; no random-tick override)
and `LilyFlowerBlock extends FlowerBlock` (static
`BooleanProperty WATERLOGGED`, `mayPlaceOn`,
`createBlockStateDefinition`, `getStateForPlacement`,
`getFluidState`; NO `useItemOn` on the block).
`LilyFlowerItem extends ItemNameBlockItem` with a `useOn`
override (signature only). Loot: both blocks one
`survives_explosion` self-drop pool. Tags: jar
`small_flowers` (block and item) are each exactly
`[deeperdarker:lily_flower]`; jar `createaddition:plants`
(item) is `[gloomy_cactus, gloomy_grass, sculk_vines,
sculk_tendrils]`; the jar NeoForge compostables data map
carries gloomy_cactus 0.5 and lily_flower 0.65. The jar
worldgen feature `gloomy_sculk_vegetation` places
`gloomy_cactus` with `Properties age=0` (weight 1 against
gloomy_grass 9) — direct evidence the block carries the
inherited `age` property.

**Correction to the slice-13 census line.** Slice 13's
next-slice note said both blocks have 0 recipe hits. The
slice-14 walk (every `recipe/**` file in EVERY namespace,
389 files: 388 deeperdarker + 1 minecraft) measures exactly
1 recipe naming either id: `data/minecraft/recipe/
orange_dye.json`, smelting 1 gloomy_cactus -> 1 orange dye
(cookingtime 200, experience 1.0) — the jar's
vanilla-namespace override of the 1.21.1 orange-dye smelting
recipe. `lily_flower` truly has 0. The artifact wins over
the note.

**Behaviour verdicts (pin surfaces grepped before carrying).**
Templates: `gloomy_cactus` rides `cactus` (pin facts:
`CactusBlock` class, state set exactly `{age}`, item present,
emission 0). The pin implements `Class::Cactus` growth
(`level/tick.rs` `cactus_random_tick`, dispatched at
`tick.rs:398`) and `CactusBlock.entityInside` hurt, so the
jar class's inherited growth/damage semantics ride the
template. `lily_flower` rides `poppy` (`FlowerBlock` +
`VegetationBlock` + `SuspiciousEffectHolder`, no template
properties, emission 0) plus the pin's own-property channel
`state_properties` (`content.rs`: "State properties of its
own, which its template does not have") declaring
`waterlogged` boolean — the jar-exact `{waterlogged}` set
(no FlowerBlock template carries `waterlogged` in the facts;
`hanging_roots` carries it alone but is a ceiling-hanging
BushBlock, rejected). Deviations: template
shapes/hardness/sounds ride both declarations (the jar's
`COLLISION_SHAPE`/`OUTLINE_SHAPE` values and the cactus
column model are unread/generated); the cactus's generated
art is a cube_all placeholder, not the jar's 14-high column.
Blocked pieces: `GloomyCactusBlock.canSurvive` and
`LilyFlowerBlock.mayPlaceOn` override their templates'
survival rules (signatures measured), so the custom soils
stay `blocked(no-gloomy-cactus-placement-soil)` /
`blocked(no-lily-flower-placement-soil)` while template
soils ride; `LilyFlowerItem.useOn` (signature only, body
unread) stays `blocked(no-lily-flower-item-use-on)` — the
re-check against slice 13's ice_lily verdict: ice_lily's
blocked piece is the BLOCK's `useItemOn`, lily_flower's
custom interaction is on the ITEM (`LilyFlowerBlock` has no
`useItemOn` in its signature listing), so the pair cannot be
jointly unblocked and each keeps its own piece; the flower's
suspicious-stew effect identity (constructor `Holder<
MobEffect>` + duration, signature only) stays
`blocked(no-measured-lily-flower-effect)` with the poppy
template's effect riding; light levels for both stay
`blocked(no-measured-light-level)` (registration code only;
templates' emission 0, slices 10–13 precedent re-derived).
Cactus growth: a growth differential (age=15 rig,
random_tick_speed 0 vs 1000) was attempted for both the mod
block and a vanilla `minecraft:cactus` differential rig and
failed identically for both in this harness
(`diag-cactusgrowth-0.1.13.log`: vanilla rig, above cell air
at 60t and 180t at speed 1000, FAIL + EXIT:1) — so growth is
recorded as riding the template's pin behaviour by citation
only and is NOT claimed proven in game this slice. The
`age=0`/`age=15` state forms themselves are proven by
readback below.

**Per-recipe verdicts.** Exactly 1 jar recipe names either
id across every recipe subtree in every namespace: smelting
`minecraft:orange_dye` (gloomy_cactus -> orange dye)
**carried in the mod's own namespace** as
`deeperdarker:orange_dye_from_gloomy_cactus` (plain-string
26.3 shape; prepared `coal_from_smelting_coal_ore` anchor).
Deviation: carrying it at its jar path
`data/minecraft/recipe/orange_dye.json` is impossible — the
packager refuses vanilla-namespace recipe files (measured:
`cargo horizon-mod build` errors "a mod adds files in its
own namespaces ... to vanilla and convention (c) tags, ..."
on that path). In 26.3 the vanilla tulip route is the
separate shapeless `orange_dye_from_orange_tulip`, so the
own-namespace smelting recipe is additive either way.
`lily_flower`: **0 recipes** — nothing carried, nothing
recorded-not-carried on the recipe axis. The 1+0 census is
re-derived by `verify_cactusflower.py` every ladder run.

**Carry shape + schema validation.**
`tools/carry_cactusflower.py` (reproducible, `--check`
green: 8 files) validates every declaration against the pin
before writing: templates must be vanilla blocks in the
prepared 26.3 facts with an item and emission 0, the cactus
template's state set must be exactly `{age}`, the poppy
template must not already carry `waterlogged`, only
closed-schema fields are emitted (`template`, `item`,
`state_properties`, `properties`), and **no `sounds` field
is emitted** (slice-3 lesson). Loader anchors re-checked in
the carry: prepared `tinted_glass` (survives_explosion
object), `coal_from_smelting_coal_ore` (smelting
plain-string ingredient). Tags: `small_flowers` block+item
carry the jar's whole lists; `createaddition:plants` is
**recorded-not-carried** — every member is declared after
this slice, but it lives in a third-party compat namespace
and the packager refuses such files (measured on this
slice's first ladder run, same error shape as the recipe
path), so slice 13's verdict stands on measured grounds
(`verify_grasslily.py` updated to assert the refusal). The
jar compostables data map is likewise not carried (no port
precedent ships item data-map entries; ice_lily's 0.65 slice
13 likewise). Generated art: `tools/gen_assets.py --check`
green (766 files total); jar-derived asset bytes **0**.
`tools/verify_cactusflower.py` independently re-derives the
census from the jar (2 blocks, templates + own property,
1+0 recipes, loot shapes, tag lists, javap signatures incl.
LilyFlowerBlock's missing useItemOn and LilyFlowerItem's
useOn, 145/149 declared, sculk_jaw undeclared) — exit 0.
Predecessor verifiers updated to the new facts (slice-11
oreline precedent): `verify_grasslily.py` and
`verify_gloomglass.py` declared count 143 -> 145, and
verify_grasslily's compat-tag assertion now pins the
packager refusal. Carried jar *data* = 1 recipe transformed,
2 loot tables transformed, the small_flowers tag values,
and 3 lang names; the jar's blockstate/model JSON was
measured, not carried.

**TDD.** Red first (`unit-red-cactusflower.log`, exit 101):
the census test references `CACTUSFLOWER_NEW_BLOCK_IDS`
etc., not found in the pre-slice runtime (7 E0425 errors).
Green after the carry: **23/23** unit tests (22 prior +
`cactusflower_census_matches_the_jar_inventory`), clippy
`-D warnings` clean, fmt clean (one wrapped const caught by
`fmt --check` and fixed via a slot `cargo fmt` mid-slice),
all carry/gen/verify checks green, package built twice
byte-identical, `check` + `fits` (`11cd443 made for`) green
(ladder `check-0.1.13.log`, `CHECK_EXIT:0`). Two ladder
attempts ended `CHECK_EXIT:1` on packager namespace refusals
alone (createaddition, then the vanilla recipe path) before
the own-namespace carry went green. Package **0.1.13**:
563,560 B, SHA-256
`a492c8fbfe7dd53f51fc19df6dfed408cb842a1c744f840bed035bd4b2847325`
(1379 entries).

**Build-local honesty.** Scoped `BUILD_LOCAL=1` for the
delivered ladder + launcher `--rebuild` exactly as slices
8–13 (unit/clippy/fmt/package/check/fits + launcher
rebuild); the forwarded-leg precedents stand measured from
slice 11 (unit remote passed; carries fail remote — jar
absent + PNG zlib mismatch; launcher forwarded stops at
ALSA/libudev) and were not re-attempted. The e2e legs ran
local through `build-slot.sh e2e` (`--offscreen` needs a
renderer, so the slot runner keeps them local).

**In game (slot-leased launcher legs, on the delivered
0.1.13 bytes).** Main (`e2e-main-0.1.13.log`, PASS +
EXIT:0): slice-1-13 legs green in the same run (portal,
broken frame, gloomslate/sculk/echo/bloom/dressed/oreline/
sculkvariants/grime/glowingveg/liteblocks/gloomglass/
grasslily recipes and rigs, temple gleam 0 -> 8, 45
chest-loot stacks). Cactusflower set (phase 4n): readbacks
parsed `deeperdarker:gloomy_cactus[age=0]` (bare placement)
at 115 200 102, `gloomy_cactus[age=15]` set explicitly at
115 200 104, `deeperdarker:lily_flower[waterlogged=false]`
(bare placement) at 116 200 102 and
`lily_flower[waterlogged=true]` at 116 200 103 — both jar
forms for each block. Smelt: furnace slots after 260 ticks
`[null, null, {minecraft:orange_dye x1}]` (input consumed,
parsed via `ctl container`) — 1 gloomy_cactus -> 1 orange
dye. Mining legs in survival, by hand: gloomy_cactus break
reply carries `"drops":{"deeperdarker:gloomy_cactus":1}` /
`"picked_up":{...:1}` (count 0 -> 1, cell air);
lily_flower break reply carries
`"drops":{"deeperdarker:lily_flower":1}` /
`"picked_up":{...:1}` (count 0 -> 1, cell air).
- Control (`e2e-control-0.1.13.log`, PASS + EXIT:0):
  unmodded game — `give deeperdarker:gloomy_cactus` answered
  `{"error":"unknown item deeperdarker:gloomy_cactus"}` (and
  lily_flower likewise), counts 0, temple refused.
- SELFTEST=cactusflower
  (`e2e-selftest-cactusflower-0.1.13.log`, FAIL + EXIT:1):
  "lily_flower asserted unchanged but count went 0 -> 1".
- Harness fixes this slice (assertions unchanged): the
  slice-10 berry-pick flake recurred on three attempts
  (state cleared, no berry item; slices 11–13 precedent)
  and the new ice_lily drop-scatter flake recurred (drop
  parsed on the ground off the x=114 platform edge) — the
  4m platform fill now extends to x=118 and a
  `tp_to_drop` pickup fallback (console tp onto the parsed
  on-ground item position from the break reply) was added
  to the ice/cactus/lily mining legs; the cactus mine leg
  breaks from above the cell on a stone-backed sand support
  (unsupported sand fell before mining in two selftest runs,
  leaving "no block" at the cell; a beside break was
  obstructed by the support stone — both measured). The
  growth differential failure is recorded under behaviour
  verdicts above with its diagnostic log; no assertion was
  weakened to pass it — the leg was removed, not inverted.
- No screenshot/visual claim is made (no rendered output
  inspected; parsed `ctl` replies only).

Deviations: template hardness/sounds/shapes ride both
declarations; gloomy_cactus's generated art is a cube_all
placeholder (the jar's 14-high column model and custom
shape values are not reproduced); its growth/prick
behaviour rides the cactus template's pin class behaviour
(cited, not proven in game — see above); lily_flower's
placement form rides the pin's false-first own-property
default (jar `getStateForPlacement` body unread); its stew
effect rides the poppy template's. Standing blocked rows
unchanged: natural generation and worldgen roles
`blocked(dimension-otherside-code-job)`, glowing/lite/
gloomglass/grasslily light levels
`blocked(no-measured-light-level)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`, sculk jaw
`blocked(no-sculk-jaw-block-entity)`.

## Slice 15 — gloomy_geyser + infested_sculk + porous_sculk_gleam (0.1.14)

**Changelog 0.1.14.** Three of the remaining-4 row are carried:
`gloomy_geyser`, `infested_sculk` and `porous_sculk_gleam`,
all on the `minecraft:sculk` template (porous plus its own
`gel_level` enum 0..6 state property), 3 transformed loot
tables, the hoe tag gaining the three, and generated art.
Declared blocks now 148 of 149 jar blockstates (1 remains);
`sculk_jaw` stays `blocked(no-sculk-jaw-block-entity)`. The
jar carries **0 crafting recipes** for the three (measured
across every recipe subtree in every namespace).

**Inventory first (measured on the 1.4.1 jar, with citations;
full walk in `census-remaining4-0.1.14.log`).**
`gloomy_geyser`: `""`-variant blockstate, `cube_top` model
(side = gloomy_sculk texture, top = own), item model the block
model, lang "Gloomy Geyser". `infested_sculk`: `""`-variant on
the jar's `block/sculk` model, item model
`minecraft:block/sculk`, lang "Infested Sculk".
`porous_sculk_gleam`: seven `gel_level=0..6` blockstate
variants on `cube_column` models (end = sculk_gleam texture,
side = per-level porous texture), item model the level-0
model, lang "Porous Sculk Gleam" (plus a shear-scrape subtitle
key, not carried — see verdicts). `sculk_jaw`: `biting=false/true`
variants on `cube_top` models, lang "Sculk Jaw" (not carried).
`DDBlocks` registers `GLOOMY_GEYSER` as
`DeferredBlock<GeyserBlock>` and the other three as
`DeferredBlock<Block>` (javap Signature confirms the
generics); `DDItems` registers none of the four (block items
ride the block registrations). Dedicated classes:
`GeyserBlock extends Block` (`animateTick`, `stepOn` only);
`InfestedSculkBlock extends Block` (constructor takes a host
`Block`; `stepOn`, `spawnAfterBreak`);
`PorousSculkGleamBlock extends Block` (static
`IntegerProperty GEL_LEVEL`; `randomTick`, `useItemOn`,
`hasAnalogOutputSignal`/`getAnalogOutputSignal`);
`SculkJawBlock extends BaseEntityBlock` (static `BITING` +
`CAN_BITE` booleans; `stepOn`, scheduled `tick`, `entityInside`,
`getCollisionShape`, `onRemove`, `newBlockEntity`) with
`SculkJawBlockEntity` (`experience` field, `stealXP`,
`storedXP`, `loadAdditional`/`saveAdditional`). Loot:
gloomy_geyser a single silk-touch-gated self-drop pool with no
else pool; infested_sculk the same single silk-gated pool but
its entry names `minecraft:sculk`, not itself (transformed
verbatim; the entry name is jar data);
porous_sculk_gleam a `survives_explosion` self-drop; sculk_jaw
a single silk-gated self-drop pool (not carried, block
undeclared). Tags: jar `mineable/hoe` values include all four
row ids; gloomy_geyser also appears in the
`alexsmobs:froststalker_fears`, `create:passive_boiler_heaters`
and `farmersdelight:heat_sources` compat tags and the
deeperdarker worldgen tags `gloomslate_replaceable` /
`overcast_column_replaceable`; infested_sculk in
`deeplands_column_base` / `deeplands_column_replaceable`.

**Correction to slice 14's next-slice guess.** Slice 14 guessed
`porous_sculk_gleam` was "the likely plain-block candidate".
The walk clears that: it carries a `gel_level` integer state,
a random tick, a `useItemOn` interaction and an analog-output
pair — none plain. Its declaration is carried as data (template
+ own enum property) with each behaviour piece blocked below;
the artifact wins over the guess.

**Behaviour verdicts (pin surfaces grepped before carrying).**
All three carried blocks ride `minecraft:sculk` (pin facts:
`SculkBlock` + `SculkBehaviour`, no properties, item present,
emission 0 — the slice-12 `gloomy_sculk` precedent): the jar
blockstates of geyser/infested are `""` forms on sculk-family
models, so the property-free template gives the jar-exact
empty state set. `porous_sculk_gleam` adds its own `gel_level`
through the pin's `state_properties` channel (`content.rs`:
"State properties of its own, which its template does not
have"; `StateProperty::Enum` values fan out in declared order,
first value default) as an enum of "0".."6" — the jar-exact
`{gel_level}` state set (no vanilla template carries a
`gel_level` property; the sculk template carries none, so
nothing is shadowed). Deviations: template
shapes/hardness/sounds and the sculk template's class
behaviour ride all three declarations; porous's placement form
rides the enum-first default `gel_level=0` (the jar
registration default is unread signature-side code). Blocked
pieces (signature presence only, bodies unread, no pin
expression claimed):
`blocked(no-geyser-animate-tick)` /
`blocked(no-geyser-step-on)`;
`blocked(no-infested-sculk-step-on)` /
`blocked(no-infested-sculk-spawn-after-break)` (the spawned
subject is not named: its identity lives in the unread
constructor/body — the host-`Block` constructor parameter is a
signature fact only);
`blocked(no-porous-sculk-gleam-random-tick)` /
`blocked(no-porous-sculk-gleam-use-item-on)` (the jar lang's
shear-scrape subtitle key is the only interaction evidence;
the subtitle key itself is not carried, slice-13/14
data-map precedent) /
`blocked(no-porous-sculk-gleam-analog-output)` (the
gel_level-driven comparator signal; the sculk template's none
rides); light levels for all three stay
`blocked(no-measured-light-level)` (registration code only;
templates' emission 0, slices 10–14 precedent re-derived).
`sculk_jaw` stays `blocked(no-sculk-jaw-block-entity)` whole:
the census confirms a `BaseEntityBlock` whose behaviour core
is its block entity (XP steal/store + save/load) with
biting/tick/entityInside pieces inseparable from it — no piece
is expressible as a plain template carry this pin, and no
predecessor slice declared it as a placeholder (unlike the
slice-2 vase / slice-7 pot, whose blocks are inert without
their BE behaviour; the jaw's state and tick pieces are its
BE's). Its `BITING`/`CAN_BITE` states, silk-only loot and hoe
membership are therefore not carried either.

**Per-recipe verdicts.** Jar recipes naming any carried id
across every `recipe/**` file in EVERY namespace (389 files:
388 deeperdarker + 1 minecraft): exactly **1** —
`compatibility/pneumaticcraft/block_heat_properties/
deeperdarker/gloomy_geyser.json`
(`pneumaticcraft:heat_properties`, cold-transforms
gloomy_geyser to gloomy_sculk) **recorded-not-carried**
(`blocked(pneumaticcraft:heat_properties)`; 0 grep hits for
that type id over the pin crates and SDK api-source,
re-derived by `verify_remaining4.py` every ladder run — the
slice-6/7/12 compat precedent). `infested_sculk` and
`porous_sculk_gleam`: **0 recipes** — nothing carried, nothing
recorded-not-carried on the recipe axis beyond the compat
entry; `sculk_jaw` also 0 (moot, undeclared).

**Carry shape + schema validation.**
`tools/carry_remaining4.py` (reproducible, `--check` green: 8
files) validates every declaration against the pin before
writing: templates must be vanilla blocks in the prepared 26.3
facts with an item and emission 0, the sculk template's state
set must be empty, only closed-schema fields are emitted
(`template`, `item`, `state_properties`, `properties`), and
**no `sounds` field is emitted** (slice-3 lesson). Loader
anchors re-checked in the carry: prepared `sculk`
(can_silk_touch string condition), `tinted_glass`
(survives_explosion object). Hoe merge is preserve-and-append
in jar relative order (gloomy_geyser, porous_sculk_gleam,
infested_sculk; sculk_jaw not added) so
`carry_echo.py`/`carry_glowingveg.py`/`carry_gloomglass.py`
`--check`s stay green (measured this slice). Recorded-not-
carried: the three third-party compat tags (packager refuses
third-party namespaces, slice-14 measured) and the four
deeperdarker worldgen tags (ride
`blocked(dimension-otherside-code-job)`, slices 9/12/13
precedent); `verify_remaining4.py` asserts no port file ships
for any of them. Generated art: `tools/gen_assets.py --check`
green (793 files total); jar-derived asset bytes **0**
(gloomy_geyser a generated cube_top reusing the generated
gloomy_sculk side texture; infested_sculk a generated cube_all;
porous seven generated cube_column models selected by
`gel_level`). `tools/verify_remaining4.py` independently
re-derives the census from the jar (3 blocks, templates + own
enum property, 1 compat recipe recorded-not-carried with 0 pin
hits, 0 crafting recipes, loot shapes incl. infested's
`minecraft:sculk` entry, hoe order, compat/worldgen tag
absence, javap signatures for all five classes, 148/149
declared, sculk_jaw undeclared) — exit 0. Predecessor
verifiers updated to the new facts (slice-11 oreline
precedent): `verify_cactusflower.py`, `verify_gloomglass.py`
and `verify_grasslily.py` declared count 145 → 148. Carried
jar *data* = 3 loot tables transformed, the hoe values, and
the 3 lang names; the jar's blockstate/model JSON was
measured, not carried.

**TDD.** Red first (`unit-red-remaining4.log`, exit 101): the
census test references `REMAINING4_NEW_BLOCK_IDS` etc., not
found in the pre-slice runtime (8 E0425 errors). Green after
the carry: **24/24** unit tests (23 prior +
`remaining4_census_matches_the_jar_inventory`), clippy
`-D warnings` clean, fmt clean, all carry/gen/verify checks
green, package built twice byte-identical, `check` + `fits`
(`11cd443 made for`) green (ladder `check-0.1.14.log`,
`CHECK_EXIT:0`). Package **0.1.14**: 574,291 B, SHA-256
`0c95183517fb3936abf8b8faa0658086c94c0e2eb3b7f23d8c7194106dd6b3be`
(1412 entries).

**Build-local honesty.** Scoped `BUILD_LOCAL=1` for the
delivered ladder + launcher `--rebuild` exactly as slices
8–14 (unit/clippy/fmt/package/check/fits + launcher rebuild);
the forwarded-leg precedents stand measured from slice 11
(unit remote passed; carries fail remote — jar absent + PNG
zlib mismatch; launcher forwarded stops at ALSA/libudev) and
were not re-attempted. The e2e legs ran local through
`build-slot.sh e2e` (`--offscreen` needs a renderer, so the
slot runner keeps them local).

**In game (slot-leased launcher legs, on the delivered
0.1.14 bytes).** Main (`e2e-main-0.1.14.log`, PASS +
EXIT:0): slice-1-14 legs green in the same run (portal,
broken frame, gloomslate/sculk/echo/bloom/dressed/oreline/
sculkvariants/grime/glowingveg/liteblocks/gloomglass/
grasslily/cactusflower recipes and rigs, temple gleam 0 → 8,
53 chest-loot stacks). Remaining4 set (phase 4o): readbacks
parsed `deeperdarker:gloomy_geyser` (bare, no properties) at
112 200 106, `deeperdarker:infested_sculk` (bare) at
113 200 106, `deeperdarker:porous_sculk_gleam[gel_level=0]`
as the bare placement at 114 200 106 and `[gel_level=6]` /
`[gel_level=3]` set explicitly at 114 200 107/108 — the jar's
forms proven. 0 jar crafting recipes, so no craft leg (census
verdict echoed in the harness log). Mining legs in survival
with an iron hoe: gloomy_geyser break reply carries
`"drops":{}` (parsed), count stays 0 after the console-tp
onto the cell, cell `minecraft:air` (its jar table is
silk-gated with no else pool; a simplified self-drop would
have delivered 1 and failed); infested_sculk likewise
`"drops":{}`, infested count 0 and `minecraft:sculk` count
unchanged after pickup onto the cell (its pool names vanilla
sculk behind the same silk gate), cell air; porous_sculk_gleam
break reply carries
`"drops":{"deeperdarker:porous_sculk_gleam":1}` /
`"picked_up"` after the console-tp retry, count 0 → 1, cell
air.
- Control (`e2e-control-0.1.14.log`, PASS + EXIT:0):
  unmodded game — `give deeperdarker:porous_sculk_gleam`
  answered `{"error":"unknown item
  deeperdarker:porous_sculk_gleam"}` (and gloomy_geyser /
  infested_sculk likewise), counts 0, temple refused.
- SELFTEST=remaining4
  (`e2e-selftest-remaining4-0.1.14.log`, FAIL + EXIT:1):
  "porous_sculk_gleam asserted unchanged but count went
  0 -> 1".
- No screenshot/visual claim is made (no rendered output
  inspected; parsed `ctl` replies only).

Deviations: template hardness/sounds/shapes and the sculk
template's class behaviour ride all three declarations;
porous's placement form rides the pin's enum-first default
`gel_level=0` (jar registration default unread); generated art
simplifies the jar's per-level side portraits to generated
cube_column colour steps. Standing blocked rows unchanged:
natural generation and worldgen roles (now including the
gloomy_geyser/infested_sculk worldgen tags)
`blocked(dimension-otherside-code-job)`, light levels
`blocked(no-measured-light-level)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`, pneumaticcraft compat
entries `blocked(pneumaticcraft:heat_properties)`, sculk jaw
`blocked(no-sculk-jaw-block-entity)`.

## Slice 16 — sculk_jaw declaration piece (0.1.15)

**Changelog 0.1.15.** The last undeclared blockstate is carried
as a declaration: `sculk_jaw` on the `minecraft:sculk` template
plus its own `biting` and `can_bite` boolean state properties,
its silk-gated self-drop loot transformed, the hoe tag gaining
it last, and generated art. Declared blocks now 149 of 149 jar
blockstates. The block-entity core and its behaviour pieces
stay blocked per piece (below). The jar carries **0 recipes**
for it.

**Inventory first (measured on the 1.4.1 jar, with citations;
full walk in `census-sculkdrop-0.1.15.log`).** `sculk_jaw`:
`biting=false/true` blockstate variants on `cube_top` models
(side texture shared, top texture per biting value), item model
the block model, lang "Sculk Jaw", loot a single silk-touch-
gated self-drop pool with no else pool. `DDBlocks` registers
`SCULK_JAW` as plain `DeferredBlock<Block>` (javap Signature);
`DDBlockEntities` holds the `SCULK_JAW` block-entity type.
Dedicated classes: `SculkJawBlock extends BaseEntityBlock`
(static `BITING` + `CAN_BITE` booleans; `stepOn`, scheduled
`tick`, `entityInside`, `getCollisionShape`,
`createBlockStateDefinition`, `getRenderShape`, `onRemove`,
`newBlockEntity`) with `SculkJawBlockEntity` (`experience`
field, `stealXP(Player,int)`, `storedXP`, `loadAdditional`/
`saveAdditional`). Tags: jar `mineable/hoe` values end with
`sculk_jaw` (its last member). Worldgen: the `ore_sculk_jaw`
configured feature (vanilla `minecraft:ore`, size 6, target
state `{biting=false, can_bite=true}` replacing the
`sculk_stone_replaceables` tag) and its placed feature (count
8) plus three biome files naming the block. Recipes: **0**
naming the block across every `recipe/**` file in every
namespace; structure templates naming it: **0**.

**Correction to slice 15's whole-block verdict.** Slice 15 kept
`sculk_jaw` blocked whole as inseparable from its block entity.
This slice re-walks it per piece (the brief's instruction): the
declaration/state/loot/tag pieces split from the BE behaviour
pieces exactly as slice 15's own porous/geyser declarations
carried data with blocked behaviours, and the jar's worldgen
feature measures the full two-property state set as data. The
artifact wins over the earlier verdict.

**Behaviour verdicts (pin surfaces grepped by symbol in
`surface.json` at `11cd443` before carrying).** The surfaces
**exist**: `Registrar::block_entity_type` /
`BlockEntitiesRegistrar::declare_block_entity_type` +
`attach_block_entity_part`, `BlockEntityPart::block_entity` /
`block_entity_tick`, `hook:tick_block` (scheduled tick),
`hook:block_step_on`, `hook:entity_inside`, and the player-XP
handles (`PlayerRef::experience`, `give_experience_points`,
`set_experience_points`, `set_experience_levels`). What does
not exist in the permitted evidence is the derivation: the
exact stolen amount and its conditions, the scheduled-tick
delay and action, the rule that sets `can_bite`/`biting`, the
per-biting collision shapes, and the `onRemove` XP handling all
live in the jar's bytecode bodies, which are not read (javap
signature listings + data files only, slices 10-15 discipline).
No behaviour piece is therefore expressible *exactly*, and each
stays blocked per piece: `blocked(no-sculk-jaw-block-entity)`
(the BE type + XP store/persistence core) /
`blocked(no-sculk-jaw-tick)` / `blocked(no-sculk-jaw-step-on)` /
`blocked(no-sculk-jaw-entity-inside)` /
`blocked(no-sculk-jaw-xp-steal)` /
`blocked(no-sculk-jaw-on-remove)` /
`blocked(no-sculk-jaw-collision-shape)` (the sculk template's
cube shape rides) / `blocked(no-measured-light-level)` (jar
level in registration code only; template emission 0). This
corrects slice 15's implicit no-surface assumption: the blocks
are derivation blocks, not absent symbols, and
`verify_sculkdrop.py` fails if any cited pin symbol disappears.
A placed jaw is therefore inert — `biting`/`can_bite` are data
states (manually settable, proven below), with no bite or XP
behaviour claimed. Template: `minecraft:sculk` (no properties,
item, emission 0) plus the pin's own-property channel for both
booleans (no vanilla template carries `biting` or `can_bite`,
re-derived from the prepared facts); the bare placement form
rides the pin's false-first defaults (`biting=false`,
`can_bite=false` — the jar registration default is unread; the
jar ore feature's placed form is `biting=false,can_bite=true`,
also proven below).

**Per-recipe verdicts.** Jar recipes naming `sculk_jaw` across
every `recipe/**` file in EVERY namespace: **0** — nothing
carried, nothing recorded-not-carried on the recipe axis (the
0-census is re-derived by `verify_sculkdrop.py` every run).

**Carry shape + schema validation.**
`tools/carry_sculkdrop.py` (reproducible, `--check` green: 4
files) validates every declaration against the pin before
writing: the sculk template must be a vanilla block in the
prepared 26.3 facts with an item, emission 0 and no properties,
no vanilla template may carry `biting`/`can_bite`, only
closed-schema fields are emitted (`template`, `item`,
`state_properties`, `properties`), and **no `sounds` field is
emitted** (slice-3 lesson). Loader anchor re-checked in the
carry: prepared `sculk` (can_silk_touch string condition).
Hoe merge is preserve-and-append in jar order (`sculk_jaw`
last, slices 4/15 discipline; every predecessor `--check` stays
green). Recorded-not-carried: the `ore_sculk_jaw` configured
feature, its placed feature and the three biome references ride
`blocked(dimension-otherside-code-job)` (slices 9/12/13/15
precedent); `verify_sculkdrop.py` asserts no port file ships
for the worldgen entries. Generated art:
`tools/gen_assets.py --check` green (801 files total);
jar-derived asset bytes **0** (two generated cube_top models
selected by `biting`, generated side/top textures).
`tools/verify_sculkdrop.py` independently re-derives the
census from the jar (blockstate variants, ore-feature state,
0 recipes, loot shape, hoe position, javap signatures for
DDBlocks/DDBlockEntities/SculkJawBlock/SculkJawBlockEntity,
pin surface symbols present, declared 149/149) — exit 0.
Predecessor verifiers updated to the new facts (slice-11
oreline precedent): `verify_cactusflower.py`,
`verify_gloomglass.py`, `verify_grasslily.py` and
`verify_remaining4.py` declared count 148 → 149 (the
remaining4 hoe assertion flipped with the jaw's declaration).
Carried jar *data* = the loot table transformed, the hoe
value, and the lang name; the jar's blockstate/model JSON was
measured, not carried.

**TDD.** Red first (`unit-red-sculkdrop.log`, exit 101): the
census test references `SCULKJAW_NEW_BLOCK_IDS` etc., not
found in the pre-slice runtime (3 E0425 errors). Green after
the carry: **25/25** unit tests (24 prior +
`sculkjaw_census_matches_the_jar_inventory`), clippy
`-D warnings` clean, fmt clean, all carry/gen/verify checks
green, package built twice byte-identical, `check` + `fits`
(`11cd443 made for`) green (ladder `check-0.1.15.log`,
`CHECK_EXIT:0`). Package **0.1.15**: 578,415 B, SHA-256
`1a5038a2232e19460c1f436c6ffdb77af7959df3e010695501893e2c31a3bba7`
(1422 entries).

**Build-local honesty.** Scoped `BUILD_LOCAL=1` for the
delivered ladder + launcher `--rebuild` exactly as slices
8–15 (unit/clippy/fmt/package/check/fits + launcher rebuild);
the forwarded-leg precedents stand measured from slice 11
(unit remote passed; carries fail remote — jar absent + PNG
zlib mismatch; launcher forwarded stops at ALSA/libudev) and
were not re-attempted. The e2e legs ran local through
`build-slot.sh e2e` (`--offscreen` needs a renderer, so the
slot runner keeps them local). Game build
(`gamebuild-0.1.15.log`, exit 0): launcher `--rebuild` on the
delivered 0.1.15 bytes, local slot.

**In game (slot-leased launcher legs, on the delivered
0.1.15 bytes).** Main (`e2e-main-0.1.15.log`, PASS + EXIT:0):
slice-1-15 legs green in the same run (portal, broken frame,
gloomslate/sculk/echo/bloom/dressed/oreline/sculkvariants/
grime/glowingveg/liteblocks/gloomglass/grasslily/
cactusflower/remaining4 recipes and rigs, temple gleam 0 → 8,
49 chest-loot stacks). Sculkdrop set (phase 4p): readbacks
parsed `deeperdarker:sculk_jaw[biting=false,can_bite=false]`
as the bare placement at 112 200 109,
`[biting=true,can_bite=true]` at 113 200 109, and the jar
ore-feature form `[biting=false,can_bite=true]` at
114 200 109. 0 jar recipes, so no craft leg (census verdict
echoed in the harness log). Mining leg in survival with an
iron hoe: break reply carries `"drops":{}` / `"picked_up":{}`
(parsed; hoe damage 1), sculk_jaw count stays 0 after the
console-tp onto the cell, cell `minecraft:air` (its jar table
is silk-gated with no else pool; a simplified self-drop would
have delivered 1 and failed).
- Control (`e2e-control-0.1.15.log`, PASS + EXIT:0):
  unmodded game — `give deeperdarker:sculk_jaw` answered
  `{"error":"unknown item deeperdarker:sculk_jaw"}` (heart
  likewise refused, temple refused, gleam 0).
- SELFTEST=sculkdrop
  (`e2e-selftest-sculkdrop-0.1.15.log`, FAIL + EXIT:1):
  "sculk_jaw asserted biting=true but bare readback is
  [biting=false,can_bite=false]".
- Harness fixes this slice (assertions unchanged): the
  slice-10 berry-pick flake recurred on the first main
  attempt (state cleared, no berry item; slices 11–15
  precedent) and passed on re-run; the first control attempt
  ran with the modded `$GAME` instead of `$CONTROL_GAME`
  (heart accepted — harness invocation error, fixed) and a
  second control attempt died silently at launch under heavy
  box load (guard deadline; kept scratch inspected, no
  assertion involved) — the delivered control leg is the
  clean re-run above.
- No screenshot/visual claim is made (no rendered output
  inspected; parsed `ctl` replies only).

Deviations: template hardness/sounds/shapes and the sculk
template's class behaviour ride the declaration; the placed
jaw is inert (no bite, tick or XP behaviour — blocked per
piece above); bare placement rides the pin's false-first
boolean defaults; generated art simplifies the jar's jaw tops
to generated cube_top textures. Standing blocked rows
unchanged: natural generation and worldgen roles (now
including the ore_sculk_jaw feature)
`blocked(dimension-otherside-code-job)`, light levels
`blocked(no-measured-light-level)`, mobs and boats
`blocked(no-entity-type-registration)`, vase pots
`blocked(no-ancient-vase-block-entity)`, catalysis book entry
`blocked(deeperdarker:catalysis)`, pneumaticcraft compat
entries `blocked(pneumaticcraft:heat_properties)`.

## Next slice

The declared-block census is complete (149/149); the remaining
deep work is the standing `blocked(dimension-otherside-code-job)`
Otherside slice (dimension type + chunk generator + custom
biomes via the pin's `DimensionsRegistrar` surface, which
exists by symbol), which also carries the worldgen rows this
campaign recorded-not-carried — now including the
`ore_sculk_jaw` configured/placed features and the three biome
references to the jaw. It fits `content`/`deep`: a dimension is
the deep tier's defining shape, and every block it places
(including the jaw ore) is already declared. In-game assertion:
form the Otherside portal as in phase 2, step the player into
it, and assert `ctl state` reads dimension
`deeperdarker:otherside` with a placed-jaw ore vein reachable
in that level (block count > 0 in a searched box; the jar's
ore feature places `{biting=false, can_bite=true}` jaws) —
against the vanilla control that the same portal cell does not
travel. The alternative queue item is the sculk_jaw
block-entity native job (surfaces cited in the slice-16
verdicts): it additionally needs an exact behaviour derivation
the javap signatures do not carry (upstream-source reading per
the campaign's authorised analysis route, recorded before any
code), and its assertion would be the XP-steal differential
(player XP parsed before/after standing on a placed jaw vs a
vanilla control cell) that this slice deliberately did not
claim. Slices 1–16 legs stay green in the same run either way.
