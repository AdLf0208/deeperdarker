# deeperdarker — Deeper and Darker for Horizon

Slice 38 (0.1.33): the potion family from the jar's brewing mixes — content-declared `deeperdarker:glowing`, `deeperdarker:sculk_affinity` and `deeperdarker:long_sculk_affinity` potions (the ee172b7 SDK's `data/<id>/horizon/potion/` registry) and the jar's `deeperdarker:sculk_affinity` mob effect, with the five `minecraft:brewing` recipes (awkward + gleam_gel -> glowing; awkward + soul_crystal and invisibility + soul_dust -> sculk_affinity; sculk_affinity + redstone and long_invisibility + soul_dust -> long_sculk_affinity), proven in game by brewing each mix and reading the bottle's parsed `minecraft:potion_contents`, a stick staying awkward while vanilla sugar brews swiftness, and drinking the glowing and sculk_affinity bottles to read the effects from `ctl effects`. Also the ee172b7/26.4.1 re-cut (use_animation on ClientHost, ModContainer facing removed). Slice 37 (0.1.32): the ancient compass's temple tracking (upstream `AncientCompassItem.inventoryTick` + `TempleTracker`): a carried compass without the `deeperdarker:temple_tracker` component searches the nearest `#deeperdarker:ancient_temple` start once (5 rings) and keeps the answer, and a `/deeperdarker compass` readout reports the needle bearing and horizontal distance. The Otherside dimension gate is not carried (the level does not exist), so the search runs in the player's own level, where the temple's deeplands biome tag never matches and the written tracker is empty; the linked bearing/distance half is proven in game by seeding the component. Slice 35 (0.1.30): the ancient vase's real family (the jar's own vase loot table replaces the simplified self-drop, the vase is re-declared on a plain waterlogged template with its three-box shape and DEEPSLATE hardness/tool gate, the decorated-pot placeholder and its invented item slot are gone, and its 0-3 experience drop runs at the pin's `exp_drop` Part). Slice 34 (0.1.29): the crystallized amber's placement state from the carried item (the amber item's `on_block_placed_by` Part reads the placed stack's `minecraft:block_entity_data` and sets the carried `fossilized` property, so a placed-back silk-touch drop reads `fossilized=true` and a second silk-touch break still drops the amber with the same stored `item`/`leech`; a plain amber stays `fossilized=false`). Slice 33 (0.1.28): the crystallized amber's silk-touch data carry (a fossilized amber broken with silk touch drops the amber item carrying the saved `item`/`leech` as `minecraft:block_entity_data`, restored when the item is placed back; a break without silk still pops the stored item). Slice 28 (0.1.24): crystallized amber's block entity (the jar's `fossilized` state, the saved `leech`/`item` pair, the Xoroshiro fossil rule, the carried amber chest table, and the stored item dropping on a break). Slice 29 (0.1.25): the gloomslate pot's block entity and one-slot container (a use inserts one item, the empty-hand click only wobbles, hoppers move it both ways, a break spills it). Slice 1 (first port): scaffolded `ports/deeperdarker` at pin `11cd443`, carrying the gloomslate stone line, the Heart of the Deep key item, and Otherside portal formation (native rule). Slice 2 (0.1.1): the ancient_temple structure data route (46 templates, 9 jigsaw pools, degradation processor) and the sculk-stone block line it references. Slice 10 (0.1.9): the glowing vegetation set (6 blocks + `bloom_berries`). Slice 11 (0.1.10): the lite-block pair (`lite_block`, `bordered_lite_block`) plus the standalone `lite` item. Slice 12 (0.1.11): `gloomy_sculk` + `soundproof_glass`. Slice 13 (0.1.12): `gloomy_grass` + `ice_lily`. Slice 14 (0.1.13): `gloomy_cactus` + `lily_flower`. Slice 15 (0.1.14): `gloomy_geyser` + `infested_sculk` + `porous_sculk_gleam` (the remaining-4 row minus blocked `sculk_jaw`). Slice 16 (0.1.15): `sculk_jaw` declaration piece (the last blockstate; BE behaviours blocked per piece). Slice 24 (0.1.20): warden helmet effect clearing + resonarium enchant exclusion. Slice 25 (0.1.21): the soul elytra's boost key (the pin's rocket formula applied as a server velocity write, with the 600-tick item cooldown). Slice 26 (0.1.22): the resonarium armor's no-durability rule at the `armor_hurt` hook. Slice 27 (0.1.23): the resonarium armor's damage-reduction rule at `living_damage_pre` (a quarter of the post-armor hit per worn resonarium piece, count handed over by the same hit's `armor_hurt`; the manual wear half is recorded blocked). Everything else is classified below.

| | |
|---|---|
| mod | Deeper and Darker 1.4.1 (NeoForge 1.21.1), KyaniteMods/DeeperAndDarker |
| class · tier | `content` · `deep` (ledger row; this slice is the overworld-reachable data+logic cut) |
| licence | **GPL-3.0 rank 1 (copyleft, publishable under GPL-3.0 with source)** — see gate below |
| pin | Horizon `ee172b7b26ebc080a62d0914363e5e3c4de68c84` + mixins `4b21053b491513f3991272cca1898e39889de06c`, game 26.4.1, `api = "0.2"`, version `0.1.33` (slice 38 re-cut at ee172b7; 0.1.32 was slice 37 at c666da0; 0.1.31 was slice 36 at c666da0; 0.1.30 was slice 35; 0.1.29 was the amber placement state in slice 34; 0.1.28 was the amber silk-touch data carry in slice 33; 0.1.27 was the sonorous staff enchantments in slice 32; 0.1.26 was the doodad sign family in slice 31; 0.1.25 was the gloomslate pot in slice 29; 0.1.24 was the amber block entity in slice 28; 0.1.23 was the resonarium armor's damage-reduction rule in slice 27; 0.1.22 was the resonarium armor's no-durability rule in slice 26; 0.1.21 was the soul elytra boost key in slice 25; 0.1.20 was the warden helmet effect clearing + resonarium enchant exclusion in slice 24; 0.1.19 was the sonorous staff sonic boom in slice 23; 0.1.18 the warden/resonarium gear family in slice 22; 0.1.17 the sculk-jaw block entity in slice 20; 0.1.16 the 7ec3f5b re-cut in slice 19; slices 1-18 ran at `11cd443`) |
| package | `deeperdarker.hmod` 0.1.33 (slice 38, 689,849 B, SHA-256 `cc51e05b693c1c1f710a453b807654ab358a17aa3d0cc5ee0dbf753731667fb3`, 1601 entries; see the slice-38 section below) · 0.1.32 (slice 37, 684,414 B, SHA-256 `9564a18ab14181581aae52ec9bc31d25747e42db881400929f463873964c521b`, 1589 entries; see the slice-37 section below) · 0.1.31 (slice 36, 677,883 B, SHA-256 `fdbb3d8672df1386fff5588117babf5cf20adbefbc46cef0d9e178493a63d2c2`, 1589 entries; see the slice-36 section below) · 0.1.30 (slice 35, 675,500 B, SHA-256 `3c83853bb012fa5ba9cd75744bd62080b04d41b5689228d354578a9b406bd7ca`, 1589 entries; see the slice-35 section below) · 0.1.29 (slice 34, 673,204 B, SHA-256 `90b8a3822d5f05d9fd312b6a90b35608e53600d695e8f5e1eb7e03c8c268b1d5`, 1589 entries; see the slice-34 section below) · 0.1.28 (slice 33, 671,853 B, SHA-256 `a3d1d319ed9fed3523bad54c4d4fe4005b05ecf4756c7f1769813ad2145aad99`, 1589 entries; see the slice-33 section below) · 0.1.27 (slice 32, 669,401 B, SHA-256 `d4eb7edface6b6ed0d6890915f4d30f622803e4866ceff5a57856643b9b790e4`, 1589 entries; see the slice-32 section below) · 0.1.26 (slice 31, 667,070 B, SHA-256 `8ff55046c7be7f06355d734d8b9852561d0e00da108aa911c162fe7e2f151809`, 1586 entries; see the slice-31 section below) · 0.1.25 (slice 29, 664,297 B, SHA-256 `d5fc5d4c6acae4042e6eee7b96abdcb17c7ac521e25f0f22d6da64cf6fe936e9`, 1582 entries; see the slice-29 section below) · 0.1.24 (slice 28, 658,392 B, SHA-256 `9c8339006b273c2aa5b55c3adb1c2afeba15c49e57afb3da3f211983eac2f863`, 1582 entries; see the slice-28 section below) · 0.1.23 (slice 27, 648,017 B, SHA-256 `537cfd00017553fb40752f32c2fec1e842772f7b8bfc53bb761a1b35c95fa25c`, 1565 entries; see the slice-27 section below) · 0.1.22 (slice 26, 645,948 B, SHA-256 `4bf4ace821e516bcf54dac518ed6c7b7336ebb72c4e0f276abc19c8cba0bcc65`, 1565 entries; see the slice-26 section below) · 0.1.21 (slice 25, 644,717 B, SHA-256 `1b94b72d2ad87e8f658da8e978e9b1ac33957956b0c22e4c73fc9e0b1f8bd701`, 1565 entries) · 0.1.20 (slice 24, 640,874 B, SHA-256 `82c242d28942eb4b65a4fa7551d46706eb4c75479c14eaf5c1d73ef9e13c3cdd`, 1565 entries) · 0.1.19 (slice 23, 637,621 B, SHA-256 `1d366c2aaa8bbc12202d9adaea563b1f013e102bbfce9837b152b29887858bac`, 1565 entries) · 0.1.18 (slice 22, 631,486 B, SHA-256 `9a2a0d89831a63b14ed9f35900d7a0ca52bc44b6a55181ad3277a46a52fb8466`, 1565 entries) · 0.1.17 (slice 20, 584,258 B, SHA-256 `47f2e3ff3595f70ca336c049f3c5ac8b2c76c944186c983edb86124883ebbc00`, 1422 entries; see the slice-20 section below) · 0.1.16 (slice 19 re-cut, 578,918 B, SHA-256 `cde53aa4c4b802116c6a9c1667fb70a822c51666f24f57d17f6897f2619de0fc`, 1422 entries; see the slice-19 section below) · 0.1.15 (slice 16) was 578,415 B, SHA-256 `1a5038a2232e19460c1f436c6ffdb77af7959df3e010695501893e2c31a3bba7`, 1422 entries · slice 15 0.1.14 was 574,291 B, SHA-256 `0c95183517fb3936abf8b8faa0658086c94c0e2eb3b7f23d8c7194106dd6b3be`, 1412 entries; see the slice-15 section below · slice 14 0.1.13 was 563,560 B, SHA-256 `a492c8fbfe7dd53f51fc19df6dfed408cb842a1c744f840bed035bd4b2847325`, 1379 entries · 0.1.13 (slice 14, 563,560 B, SHA-256 `a492c8fbfe7dd53f51fc19df6dfed408cb842a1c744f840bed035bd4b2847325`, 1379 entries; see the slice-14 section below) · slice 13 0.1.12 was 557,784 B, SHA-256 `34d5b71a994d0567f24d9c832bbed1409304523f93d56320d5f6bf8d9ca8d3db`, 1362 entries · slice 12 0.1.11 was 551,815 B, SHA-256 `47710ee6d27284704b403f62a27b21552548ff90001dd9ef90c1e4f811755cdd`, 1344 entries · slice-11 0.1.10 was 545,895 B, SHA-256 `40308c5dcb6e396bb8fe27896d181d513a8be3fd4f10682d6b86ca80b0d1db29`, 1325 entries · slice-10 0.1.9 was 539,387 B, SHA-256 `f50bc30bf2ab8ede2bae1900ff885a13b96273dfbd20cfad477e22130c5d7384`, 1304 entries · slice-9 0.1.8 was 525,392 B, SHA-256 `9913a64c35ad23e959b04e4f4ac55ecbf8bf96f95353dc5b9bcbe9c1e97e43d3` (1256 entries) · slice-8 0.1.7 was 510,976 B, SHA-256 `a81b8eb42979e3c4a7c3dd9d29416b0607763187057055c9185d540f8851707e` (1210 entries) · slice-7 0.1.6 was 448,903 B, SHA-256 `104ad64f622acb7220850ecc8d63eea810fa66da722abcaa656acb3a8ee94885` (1016 entries) · slice-6 0.1.5 was 418,751 B, SHA-256 `c84e22199233b8e809c93b822cde393ed86fe144d43454d0fd0fc5d1706443ac` (922 entries) · slice-5 0.1.4 was 334,186 B, SHA-256 `7ea20391cf134929bc75da3aa8c2b47439960d10a52bd1f33db9f996609902f2` (651 entries) · slice-4 0.1.3 was 299,111 B, SHA-256 `c4fffe96c330cf9da50483471debd4947516f49e12f1ef3406bef3e8fe9e8c74` · slice-3 0.1.2 was 251,130 B, SHA-256 `37c71ded5451785a43b3459f4d248f503ab0e42fbf2f92bdd1d006d981647a81` · slice-2 0.1.1 was 234,157 B, SHA-256 `ead738422c7f672c86efb5f6c33b01d4f11046691641458807c4169dc84096ed` · slice-1 0.1.0 was 36,672 B, SHA-256 `8cb9752f7b147fb7465060827001d691385788ea3b563193998d6d4dd2d66a72` |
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
| sculk stone line used by the temple (sculk_stone, cobbled/polished, bricks, tiles, smooth, cut, chiseled, tile stairs/slab, smooth stairs/slab/wall, cut wall, 4 sculk ores, sculk_gleam, sculk vines/tendrils + plants, ancient_vase, crystallized_amber) | **tested** (slice 2) — declarations + self-drop loot + generated art; temple templates place them; polished/bricks/tiles + gleam_gel_block recipes crafted in game (phase 6). Ore/vine loot is simplified self-drop (jar: silk-touch-or-raw alternatives for ores); the ancient vase now carries the jar's exact table (slice 35: silk touch keeps the vase, else two weighted pools, plus the 0-3 experience drop) |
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
| sculk_jaw (the last blockstate, 149/149 after slice 16) | **tested** (slices 16, 20) — declaration (`sculk` template + own `biting`/`can_bite` booleans, the jar constructor's default `{biting=false, can_bite=true}` and the per-`biting` collision table: empty while biting) + silk-gated self-drop loot transformed + hoe tag (last) + generated art; bare/`biting=true,can_bite=true`/ore-form readbacks and no-silk mining (drops nothing) in game (slice 16); slice 20 added the declared block entity with its saved `experience` store (0 → merged 7 → 0 on re-create, parsed from `data get block`), the feet-y collision differential (201 on the non-biting cube vs 200 inside the biting jaw) and the entity-inside bite (exactly 3 health in survival; stone control unchanged) in game. `blocked(no-sculk-jaw-step-on)` (`block_step_on` is listen-only with no host), `blocked(no-sculk-jaw-xp-steal)` (no player handle in `entity_inside`), `blocked(no-player-total-experience-setter)`, `blocked(no-sculk-jaw-on-remove)` (no `popExperience` surface), `blocked(no-measured-light-level)`; the scheduled-tick action is implemented but has no schedule source until step-on is expressible |
| potions + mob effect (jar `DDEffects.SCULK_AFFINITY`, `DDPotions.GLOWING`/`SCULK_AFFINITY`/`LONG_SCULK_AFFINITY`, `DeeperDarkerEvents.registerBrewingRecipes`) | **tested** (slice 38) — the `deeperdarker:sculk_affinity` mob effect (`data/deeperdarker/horizon/mob_effect/sculk_affinity.json`, beneficial 0x00ffd0, generated 18x18 icon) and the three content potions (`data/deeperdarker/horizon/potion/{glowing,sculk_affinity,long_sculk_affinity}.json`: 3600 glowing, 3600/9600 sculk_affinity) with the jar's five `minecraft:brewing` recipes and the lang keys; in game all five mixes brew to the parsed `minecraft:potion_contents` potion ids with the reagent consumed, a stick leaves awkward, vanilla sugar brews swiftness (never a mod potion), and drinking glowing/sculk_affinity applies 3528/3529-tick effects read from `ctl effects`. `SELFTEST=potions` asserts glowing is still awkward (FAIL/1). Recipe `potions.png` frame read open |
| remaining recipes (685 total incl. compat subtrees) | not ported except the 2 slice-1 shaped recipes, the 4 slice-2 shaped recipes, the 13 slice-4 echo-wood recipes, the 11 slice-5 bloom recipes, the 73 slice-6 dressed-stone recipes, the 17 slice-7 oreline recipes, the 51 slice-8 sculkvariants recipes and the 9 slice-9 grime recipes, and 0 slice-10 glowing-vegetation recipes (the jar ships none for that family, measured across every recipe subtree), the 3 slice-11 lite recipes (all three crafted in game; the enriched_gloomslate_bricks loot table is also carried transformed since slice 11), and the 1 slice-12 soundproof_glass recipe (crafted in game; gloomy_sculk has no jar crafting recipe — its one recipe-subtree hit is a pneumaticcraft heat-properties compat entry, recorded-not-carried), and 0 slice-13 grasslily recipes (the jar ships none for gloomy_grass/ice_lily, measured across every recipe subtree), and the 1 slice-14 cactusflower recipe (the jar's vanilla-namespace smelting `minecraft:orange_dye` for gloomy_cactus, carried in the mod's own namespace as `orange_dye_from_gloomy_cactus` because the packager refuses vanilla-namespace recipe files — measured — and smelted in game; lily_flower has 0 jar recipes in any namespace), and 0 slice-15 remaining4 crafting recipes (the jar ships none for gloomy_geyser/infested_sculk/porous_sculk_gleam in any namespace, measured across every recipe subtree; gloomy_geyser's one hit is the pneumaticcraft heat-properties compat entry, recorded-not-carried) (tiles + polished slab + light + brick stairs crafted, ores smelted/blasted in game; the rest of each family carried, not separately crafted); the 5 potion brewing mixes are carried as `data/deeperdarker/recipe/*_potion_from_*.json` and brewed in game (slice 38); the echo/bloom boat/chest-boat recipes are not carried (no boat entity/block carried yet); the 57 Mekanism/Create compatibility crushing/enriching recipes for the gloomslate family and the 26 Mekanism compatibility recipes for the sculk variants are not carried (other mods' machine types) |
| warden gear / smithing templates / soul elytra / sonorous staff / ancient compass | **tested (slice 22, items+recipes)** — 24 items declared (warden + resonarium armor sets and tools, reinforced_echo_shard, resonarium, resonarium_plate, soul_elytra, sonorous_staff, ancient_compass) on their vanilla templates with the upstream armor/tier numbers and equipment assets; 25 jar recipes carried (18 smithing_transform + 2 template duplications + 7 shaped/shapeless), 13 vanilla item tags merged and `deeperdarker:scutes` carried; in game both chestplates smithed with all three inputs consumed and the worn armor attribute read 9/4 then 8/2. The items' code behaviours: the warden helmet's effect clearing and the resonarium armor's non-enchantability + exclusion tag **are** carried and tested (slice 24: `inventory_tick` clears blindness/darkness on the head slot while a no-helmet control keeps them; the resonarium chestplate gets no table offers `[0,0,0]` vs the diamond control `[1,3,3]`; a carried protection 4 on the resonarium piece changes no magic damage while the diamond control's protection reduces it 8.4 vs 10.0); the `/enchant` command refusal **is** carried and tested since slice 36 (the pin's `supports_enchantment` ItemPart hook answers for the four armor pieces: an excluded `/enchant protection` is refused and the held stack keeps no enchantments while the diamond control accepts the same command and a non-excluded unbreaking still applies); the soul elytra's boost **is** carried and tested (slice 25: the boost key raised a gliding soul elytra's horizontal speed by the pin's rocket formula, a second press inside the 600-tick cooldown did not, a plain minecraft:elytra control was not boosted; the pin's player_elytra_boost is a listen-only notice, so the key mapping + payload route carries the trigger and the boost is a velocity write, no rocket entity); ancient compass structure tracking **is** carried and tested since slice 37 (the `deeperdarker:temple_tracker` component written once per stack by `inventory_tick` from the pin's `find_nearest_structure`, and a `/deeperdarker compass` readout of the vanilla needle bearing + horizontal distance; the Otherside dimension gate is not carried because the level does not exist, so the search runs in the player's own level where the temple's deeplands biome tag never matches and the tracker is written empty, while the linked bearing/distance is proven in game by seeding the component; the client needle model property is not carried), the sculk transmitter's link is `blocked(no-use-hook-player-state-persistence)` (slice 30); the sonorous staff's sonic boom **is** carried and tested (slice 23: `release_using` ray with the charge formula, quadratic drop-off, wall stop, knockback and 20-tick cooldown; the `volume`/`reverberation` levels are read off the staff since slice 32, their declarations carried). Trim item-model overlays and state-dependent compass/staff/elytra models are simplified to one generated model each. Slice 26 adds the resonarium armor's no-durability rule (`armor_hurt` zeroes every resonarium piece's `new_damage`, upstream `DeeperDarkerEvents.armorHurtEvent`); Slice 27 adds the resonarium armor's damage-reduction rule at `living_damage_pre` (a quarter of the post-armor hit per worn piece, count handed over by the same hit's `armor_hurt`), proven in game by the 8-damage hit differential (bare 8.000, diamond chestplate 6.464, resonarium chestplate 4.848); the manual armor wear half stays `blocked(no-living-hurt-and-break-in-living-damage-pre)` |
| entities (13) + vanilla animation definitions + boats | blocked(no-entity-type-registration) |
| block entities (amber, pot, transmitter, signs) | amber **tested** (slices 28, 33, 34) — the `crystallized_amber` block entity with the jar's `fossilized` state, the saved `leech`/`item` pair, the Xoroshiro fossil rule and the carried amber chest table; a fossilized amber drops its stored item on a break, and a silk-touch break instead drops the amber item carrying the saved `item`/`leech` as `minecraft:block_entity_data` (slice 33), which a placed-back amber restores; the placed-back amber reads `fossilized=true` from that carried component through the amber item's `on_block_placed_by` Part (slice 34, upstream `getStateForPlacement`), and a second silk-touch break of it still drops the amber with the same data while a plain amber stays `fossilized=false`; the leech spawn and the renderer stay recorded blocked. pot **tested** (slice 29) — the `gloomslate_pot` block entity with its one-slot container (`Items`, every face, insert and take, no menu): a use inserts one item through the ITEMS capability while the pot is empty or holds the same stack below max (positive wobble block event, insert sound, `used` stat), an empty-hand click only wobbles (it never takes the item out), a hopper moves the stack out and back, and a break spills it; the wobble's stored fields, the pottery-sherd decorations, the pot item's component round trip, the cracked-on-break state and the renderer are recorded blocked/not ported in the slice-29 section. transmitter **blocked** (slice 30: `blocked(no-use-hook-player-state-persistence)` — the pin restores the acting player's held stack, persistent data and attachments after a use hook, measured on five routes); signs **tested** (slice 31) — the eight echo/bloom sign forms (standing, wall, hanging, wall hanging) place/readback and edit front/back text, colour, the glowing flag and the waxed refusal through the pin's own sign block entity, since the jar's `DDSignBlockEntity`/`DDHangingSignBlockEntity` only override `getType()` and its blocks are vanilla sign classes with the ECHO/BLOOM wood types; the sculk jaw's BE has been carried since slice 20 |
| Otherside dimension, biomes, worldgen features, chunk generator | blocked per part (slice 17 gate audit in `gate-otherside-0.1.16.log`, slice 18 re-gate in `gate-passage-farlevel-0.1.16.log`, slice 19 re-gate at 7ec3f5b in `repin-7ec3f5b/gate-otherside-7ec3f5b.log`): registration/`minecraft:noise`/Points biome source/dimension-type mapping/ore_sculk_jaw data PRESENT by symbol and shape (re-measured slice 18); 10 custom-type configured features: `FeatureType` registration PRESENT at 7ec3f5b (slice 19) but `blocked(no-feature-type-derivation)` (their semantics live in unread bytecode bodies); mod-entity biome spawners `blocked(no-entity-type-registration)` (trim; re-measured slice 19: still absent); portal cross-level travel `blocked(no-portal-cross-level-passage)` (slice 19: `destination_level` Passages still refused `FarLevel` in pin game code at 7ec3f5b) — dimension therefore not shipped |
| ancient_temple structure (46 templates, 9 pools/46 elements, `minecraft:jigsaw` definition, structure set) | **tested** (slice 2) — `/place structure` generates it in game at a fresh anchor; signature `sculk_gleam` 0 → 8 (≥5 from any start template), `sculk_stone_tiles` 0 → 238. Natural generation still blocked (below) |
| ancient_temple_degradation processor list (1 `minecraft:rule`, 29 rules) | **tested (carried + decodes)** (slice 2) — placed temple generates through pools naming it; per-rule effect counts not separately asserted. 26.3 upgrade: block states `Name/Properties` → `id/properties`; the vase rule is `random_block_match` instead of `random_blockstate_match{safe:false}` (see slice-2 section) |
| ancient_temple chest loot tables (5) | **tested** (slice 3) — all five carried in 26.3 shape; placed temple chests rolled live loot in game (40 stacks over 6 chests, incl. new sculk_bone/grime_ball). One entry blocked: the basement table's catalysis book, `blocked(deeperdarker:catalysis)` (see slice-3 section) |
| ancient_temple mob templates (`shattered`, `sculk_snapper` entities) | blocked(no-entity-type-registration) — templates carried; the two entities do not spawn |
| ancient_temple natural generation (biome `#deeperdarker:has_structure/ancient_temple` = `deeplands` only) | blocked(dimension-otherside-not-shipped) — deeplands is an Otherside biome and the dimension is not registered (slice 17: portal channel absent); `/place structure` bypasses the biome check (measured), natural placement waits for the dimension |
| gloomaze structure (16 templates + 1 biome tag) | blocked(no-gloomaze-structure-definition) — the jar ships the 16 template NBTs and the `has_structure/gloomaze` biome tag only: no structure definition, template pool, structure set or processor list names them, and upstream's registration + piece classes are commented out at v1.4.1 (still on `neoforge-26.1`), so `/place structure deeperdarker:gloomaze` has no referent to carry (slice 21; evidence `gate-gloomaze-0.1.17.log`) |
| portal travel to the Otherside | blocked(no-portal-cross-level-passage) — re-measured slice 18: `LevelRef::register_passage` + `Passage.destination_level` exist in the SDK, but a cross-level passage is never sent to clients and is refused `PassageCrossRefusal::FarLevel` when crossed (`native_passage_cross.rs:234` in the pin game code; `player_passage_cross` never fires for it), so the Passage channel cannot carry step-in travel to another level at this pin; game portal detection is still exact-vanilla-id (`portal_axis` needs `minecraft:nether_portal` by name), `entity_portal` is listen-only and `entity_travel_to_dimension` can cancel but not retarget (slices 17-18) |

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

## Slice 17 — Otherside dimension gate audit (no bump, audit-only complete)

**Changelog: none.** No code, content or package change: the
delivered bytes stay 0.1.15 (578,415 B, SHA-256
`1a5038a2232e19460c1f436c6ffdb77af7959df3e010695501893e2c31a3bba7`,
1422 entries), rebuilt byte-identical in this slice's ladder
(`check-0.1.15-gate.log`, `CHECK_EXIT:0`). This slice is the
gate-first audit the brief asked for; the full per-part grep
evidence is `gate-otherside-0.1.16.log` in the evidence dir.
An evidence-only slice is not a version, so nothing is bumped
or published.

**Gate verdicts (per part, pin `11cd443`).** PRESENT by symbol
and shape: `DimensionsRegistrar::{add_dimension,
add_chunk_generator, add_biome_source, add_density_function_type}`
+ `Registrar::register_dimension` (sdk `parts/dimensions.rs`);
the jar's own route needs no custom generator — `generator:
minecraft:noise`, a carried `noise_settings` datapack file and
`BiomeSourceKind::Points` (the jar multi-noise parameters
field-for-field: deeplands/echoing_forest/blooming_caverns/
overcast_columns points), dimension-type fields all mappable
except `effects` and the `fixed_time` value (twilightforest
precedent). The jar density graph names only vanilla density
types (0 custom density-function files). `ore_sculk_jaw` is a
vanilla `minecraft:ore` feature — present as data.
ABSENT/blocked: portal destination binding —
`blocked(no-portal-destination-registration)`: game portal
detection is exact-vanilla-id (`portal_axis` =
`is_block(state, named.nether_portal)` with the name resolved
literally in `data.rs` named_blocks), so `otherside_portal` on
the nether_portal template is never counted as a portal by
the game and travels nowhere today; `entity_portal` is
listen-only, `entity_travel_to_dimension` can cancel but its
`dimension` field is read-only — no surface ties a mod portal
block to a destination level. 10 jar configured features use
custom `deeperdarker:*` types (`otherside_column`, `vine`,
`glowing_roots`, `blooming_stem`, `pool`, `sculk_gleam_blob`,
`sculk_tendrils`): `blocked(no-feature-type-registration)`
(0 `FeatureType` hits in api-source and `surface.json`,
re-counted this slice). Biome monster spawners naming
unregistered mod entities (sculk_centipede/snapper/shattered/
sludge): `blocked(no-entity-type-registration)`, trimmable.
**Decision:** audit-only. The brief's in-game assertion is
portal entry (`ctl state` dimension `deeperdarker:otherside`
after stepping into a formed portal); that channel is absent,
and a player-poll-plus-`teleport_to_level` substitute was
considered and rejected for this slice — it would ship travel
with no exit-portal linking/creation, no non-player travel
and no upstream-derived destination semantics
(`getPortalDestination` body derivation-absent; javap
signatures only), while a dimension-without-portal subset
(twilightforest/eternal_starlight precedent of `/execute in`
entry) does not meet the brief's assertion and risks the
0.1.15 legs on unmeasured datapack decode behaviour for
trimmed biomes/features. No XP-steal differential is claimed
(slice-16 derivation block stands). Slices 1–16 legs: the
0.1.15 e2e logs stand on the byte-identical package and both
acceptance gates are green (below); the ladder was re-run
fresh this slice.

## Slice 18 — Otherside Passage re-gate (no bump, audit-only complete)

**Changelog: none.** No code, content or package change: the
delivered bytes stay 0.1.15 (578,415 B, SHA-256
`1a5038a2232e19460c1f436c6ffdb77af7959df3e010695501893e2c31a3bba7`,
1422 entries), rebuilt byte-identical twice in this slice's
ladder (`check-0.1.15-slice18.log`, `CHECK_EXIT:0`). This slice
re-gates slice 17's portal verdict against the new Passage
surface the brief named; the full evidence is
`gate-passage-farlevel-0.1.16.log` in the evidence dir. An
evidence-only slice is not a version, so nothing is bumped or
published (no 0.1.16 was taken this slice).

**Gate verdicts (per part, pin `11cd443`, re-derived this
slice — the orchestrator audit was not inherited blindly).**
PRESENT: `Registrar::register_dimension` + trait
`DimensionsRegistrar` (`parts/dimensions.rs:36`, `:82-85`),
`DimensionSettings` with the noise-dimension fields the jar
needs (`world/dimension.rs:92`: `generator: minecraft:noise`,
`noise_settings`, `biome_source: Points` + `biome_points`
field-for-field the jar's four multi-noise parameters,
dimension-type fields all mappable except `effects` and the
`fixed_time` value), `register_chunk_generator`
(`parts/dimensions.rs:47`; not needed — the jar route is
`minecraft:noise`), `register_biome_source` (not needed —
Points suffices). ABSENT for cross-level travel:
`LevelRef::register_passage` exists and `Passage` carries
`destination_level`, but a cross-level passage is never sent
to clients and is refused `PassageCrossRefusal::FarLevel`
when crossed — pin game code
`native_passage_cross.rs:234` (`if p.destination_level.is_some()
{ return Err(Refusal::FarLevel) }`), its `FarLevel` test at
`:596`, the hub leg agreeing (`lan/hub/passage_cross.rs:27`),
and `docs/modding/src/how-to/passages.md` ("Into another
level": a client never holds it, `cross_passage` returns
`UnknownPassage`); `player_passage_cross` never fires for
such a passage (`hooks/player_passage_cross.rs:28`). The
brief's specified channel — wire step-in travel through
Passage — is therefore gated shut at this pin:
`blocked(no-portal-cross-level-passage)` (sharpened from
slice 17's `blocked(no-portal-destination-registration)`).
STILL ABSENT (re-measured, 0 hits in the SDK crates and in
`surface.json`): `register_feature_type`/`FeatureType` and
`register_entity_type` — the 10 custom-type configured
features stay `blocked(no-feature-type-registration)` and
the biome mod-entity spawners stay
`blocked(no-entity-type-registration)` (trim). The
poll-plus-`teleport_to_level` substitute remains rejected
exactly as slice 17 recorded (player-only travel, no
exit-portal linking/creation, no non-player travel, upstream
destination semantics derivation-absent; it is also not the
brief's Passage channel), and a dimension-without-portal
subset (twilightforest precedent) does not meet this brief's
step-in assertion. Decision: audit-only; the brief's
in-game assertions (step into the formed portal, `ctl state`
dimension `deeperdarker:otherside` parsed, jaw vein
`sculk_jaw[biting=false,can_bite=true]` count > 0 in that
level, vanilla no-travel control) cannot be exercised
through the specified channel until clients can follow a
player into another level. No XP-steal differential is
claimed (slice-16 derivation block stands).

**Build-local honesty.** Forwarded first per the 2026-12-13
tightening: the `build` step ladder ran forwarded
(`check-0.1.15-slice18-forwarded.log`): unit 25 passed,
clippy and fmt clean remotely, then the step failed —
`carry_*`/`verify_*` steps hit `PermissionError` on the
absolute local prepared-resources path
(`/home/adlf/Desktop/horizon/.local/horizon-client/26.3/facts.json`
unreachable from the remote box), `gen_assets --check`
mismatched PNG bytes remotely, `verify_loot` found no
prepared resources remotely, and `cargo-horizon-mod` refused
to run remotely (`GLIBC_2.44 not found`). Scoped
`BUILD_LOCAL=1` local ladder then ran green on the same
step (`check-0.1.15-slice18.log`, `CHECK_EXIT:0`): **25/25**
unit tests, clippy `-D warnings` clean, fmt clean, all
carry/gen/verify checks green, package built twice
byte-identical (578,415 B, SHA-256 above, 1422 entries),
`check` + `fits` (`11cd443 made for`) green. The launcher
game build was not re-run: the delivered bytes are unchanged
and the slice-16 launcher build on these bytes stands. The
0.1.15 e2e legs stand on the byte-identical package
(slice-17 audit-only precedent): main PASS + EXIT:0,
control PASS + EXIT:0, SELFTEST=sculkdrop FAIL + EXIT:1.
Gates fresh this slice: `check-slice.py deeperdarker
--strict` exit 0; `check-e2e-logs.py deeperdarker --strict`
exit 0 (49/49 logs ok). No screenshot/visual claim is made
(no rendered output inspected this slice).

## Slice 19 — re-cut at 7ec3f5b + Otherside gate re-verification (0.1.16)

**Changelog 0.1.16.** Required re-cut of the port to the campaign pin
Horizon `7ec3f5b46c2cd06bff377e8080bffef3e7edff19` (+ mixins
`e59da9094f0c2fdda6c627fe9eff22dec6a906f0`, launcher 0.2.110), no new
content family: the manifest `[native].horizon` identity, the per-port
SDK and the tools' pin paths move; every carried declaration, recipe,
tag, loot table and generated asset is unchanged (149/149 jar
blockstates). The Otherside gate was re-verified at the new pin before
other work in this family, per the queue instruction.

**Gate verdicts at 7ec3f5b** (full evidence
`repin-7ec3f5b/gate-otherside-7ec3f5b.log`):

- `blocked(no-portal-cross-level-passage)` **STANDS**: `Passage.destination_level`
  still exists, but a cross-level passage is still refused
  `PassageCrossRefusal::FarLevel` (`crates/horizon-client/src/game/modding/
  native_passage_cross.rs:234` at 7ec3f5b; `crates/horizon-mod-vocab/src/
  world/passage.rs` says "until clients can follow a player into another
  level"; `player_passage_cross` never hears such a crossing). Portal
  detection is still exact-vanilla-id (`horizon-world/src/level/
  portal_travel.rs` `portal_axis` = `is_block(state, named.nether_portal)`).
- `blocked(no-feature-type-registration)`: **symbol half RETIRED,
  derivation half stands.** `Registrar::register_feature_type`,
  `FeaturesRegistrar` and `FeatureType` are PRESENT at 7ec3f5b
  (`sdk/7ec3f5b/api-source/crates/horizon-mod-vocab/src/parts/features.rs:20`,
  `src/world/feature_type.rs:25`; 12 `FeatureType` hits in `surface.json`).
  The jar's 10 custom-type configured features still cannot be implemented
  faithfully: their behaviour lives in unread bytecode bodies (no
  derivation), and the dimension they generate in cannot be entered, so
  they are recorded `blocked(no-feature-type-derivation)`.
- `blocked(no-entity-type-registration)` stands (`register_entity_type`
  0 hits in the SDK crates): the biome monster-spawner entries stay
  trimmed.

No Otherside dimension is registered and no travel is wired: the brief's
in-game assertion (step into the formed portal, `ctl state` dimension
`deeperdarker:otherside`) cannot be exercised through the specified
Passage channel, and the two substitutes (poll + `teleport_to_level`; a
dimension without a portal) remain rejected exactly as slices 17-18
recorded. An evidence-only gate result is not a version by itself; the
version below comes from the re-cut.

**Re-cut.** `ports/tools/repin-port.sh deeperdarker --bump patch --apply`
(the engine now names 7ec3f5b): manifest version 0.1.15 -> 0.1.16,
`[native].horizon` -> `7ec3f5b…`, `.horizon/sdk` staged from
`ports/_shared/sdk/7ec3f5b`. `Cargo.toml` version bumped;
`tools/check.sh`, `tools/e2e.sh`, the six pin-reading verifiers and the
two diagnostic scripts flipped to 7ec3f5b paths;
`ports/_shared/sdk/7ec3f5b/api-source` extracted from its tarball for the
verifier grep. All 16 `carry_* --check`s and all 15 `verify_*` pass against
the new pin checkout (pure-python steps; no host cargo).

**Hosted evidence (Tier G; hosted is the only pipeline for this slice).**
Runs in `AdLf0208/deeperdarker` on `test/github-actions-deeperdarker`:

- `50264244846` (groundbox-2vcpu, `ROUTE_DECISION backend=groundbox
  kind=full`): ladder green; e2e main PASS + EXIT:0; the inverted SELFTEST
  leg failed EXIT:1 as required, but the job went red because the harness
  did not print the pipeline's marker. Fixed in `tools/e2e.sh` (`fail()`
  now appends `(selftest, must fail)` / `(selftest: must fail)` for the
  inverted assertions only).
- `50267004639` (groundbox, green): ladder + e2e + accepted SELFTEST;
  package 578,519 B sha `9a015332…`.
- `50268933909` (github-hosted ubuntu-24.04, green, final): the new
  README committed to the test branch and the package rebuilt; unit
  **25/25**, clippy/fmt clean, package built twice byte-identical,
  `check` + `fits` (`7ec3f5b made for`) EXIT:0, e2e main PASS + EXIT:0,
  inverted SELFTEST FAIL + EXIT:1.

Package **0.1.16**: **578,918 B**, SHA-256
`cde53aa4c4b802116c6a9c1667fb70a822c51666f24f57d17f6897f2619de0fc`,
1422 entries (bumped for the required re-cut: the pin line and README are
product bytes). Final gates: `check-slice.py deeperdarker --strict` exit 0,
`check-e2e-logs.py deeperdarker --strict` exit 0 (51/51 logs),
`verify-sdk-package.py deeperdarker` 1/1 verified.

Visual: screenshots read-open 1 frame(s), sha256 5a95c2bea439cb56b218ee215e47f682ec9ba23992beff995ba5f9d1a13f4795, verdict recorded, PNGs deleted

CI: backend=github (ROUTE_DECISION backend=groundbox kind=full runner_label=groundbox-2vcpu-ubuntu-2404 on the first dispatch; final accepted run 50268933909 push-triggered on ubuntu-24.04); single backend for the final run: no other backend tried

## Slice 20 — sculk_jaw block entity, entity-inside bite, tick re-arm (0.1.17)

**Upstream derivation (authorised source route, recorded before code).** Shallow clone of
`KyaniteMods/DeeperAndDarker` at tag `v1.4.1` (commit `f7ba235d078411a1165a8cac184adfe0ccc8cebe`,
the tag the licence gate already used; clone deleted after this record). Files read:
`src/main/java/com/kyanite/deeperdarker/content/blocks/SculkJawBlock.java`,
`.../content/blocks/entity/SculkJawBlockEntity.java`, `util/DDDamageTypes.java` (the bite
source) and the generated `data/deeperdarker/tags/entity_type/sculk.json`.

| piece | derived semantics |
|---|---|
| default state | the constructor registers `{biting=false, can_bite=true}` |
| `stepOn` | returns for a creative or crouching player and for a `Monster` whose type is in `deeperdarker:sculk` (tag values at v1.4.1: phantom, warden, angler_fish, anger_pot, fear_pot, sorrow_pot, sculk_centipede, sculk_leech, sculk_snapper, shattered, shriek_worm, sludge, stalker). On a `can_bite` jaw with a living entity: set `biting=true` (flag 3), hurt **3** (`deeperdarker:bite`; the victim is the source's target, no attacker), `stealXP(player, 4)` for a player, `scheduleTick(pos, this, 35)` |
| `tick` | if `biting`, clear it (flag 3) |
| `entityInside` | no `can_bite`/`biting` guard: every living entity is hurt **3**, and a player also loses XP through `stealXP(player, 4)` |
| `getCollisionShape` | empty `(0,0,0,0,0,0)` exactly while `biting`, else the inherited sculk cube |
| `onRemove` | when the block changes, the server level pops `storedXP()` at the position |
| `stealXP` | if `experienceLevel == 0 && totalExperience < xp`: store the total and zero it; else store `xp` and `giveExperiencePoints(-xp)`; `experience` is saved/loaded under that key |

**Carried as content (this slice).** `data/deeperdarker/horizon/block/sculk_jaw.json` gains the
jar constructor's `default_state` `{biting=false, can_bite=true}` and a `biting`-keyed
`collision_shapes` table (empty while biting, the sculk cube otherwise).
`carry_sculkdrop.py` emits both (`--check` green, 4 files) and `verify_sculkdrop.py` re-derives
them from the jar. This retires the slice-16 `blocked(no-sculk-jaw-collision-shape)` row and the
bare-placement `can_bite=false` deviation.

**Native part (this slice).** `SculkJaw` implements `BlockPart` + `BlockEntityPart`;
`Hooks::register` calls `declare_block_entity_type("sculk_jaw", ["deeperdarker:sculk_jaw"])`
and `attach_block_entity_part`. `block_entity` supplies `{experience: 0}` (the upstream saved
store); `entity_inside` queues `EntityWrite::Hurt { source: None, amount: 3 }` for a living
swept entity (the upstream entity-inside damage); `tick_block` clears `biting` (the upstream
scheduled-tick action). Pure rules in `runtime.rs`: `SCULKJAW_BITE_DAMAGE` (3.0),
`SCULKJAW_BITE_XP` (4), `SCULKJAW_BITE_TICKS` (35), `steal_xp`, `step_bites`, `inside_hurts`,
`clears_biting_on_tick`.

**Blocked per piece (pin write surface, with symbols).**
- `blocked(no-sculk-jaw-step-on)`: `block_step_on` is declared `contract = "listen"` with **no
  host** (`horizon-mod-vocab/src/hooks/block_step_on.rs`: `fn block_step_on();`, the generated
  `BlockStepOnEvent` holds only dimension/entity/kind/state/position), so upstream's
  setBlock/hurt/stealXP/scheduleTick has no write surface.
- `blocked(no-sculk-jaw-xp-steal)`: `entity_inside` gets a `LevelRandomHost` (the hook declares
  `host = "level"`); every XP write lives on `PlayersServerHost` (`host/players.rs:1468,1473,1560`).
- `blocked(no-player-total-experience-setter)`: `player_experience` reads level/progress/total
  (`host/players.rs:552`) but the writes set progress and level only; nothing writes
  `totalExperience`.
- `blocked(no-sculk-jaw-on-remove)`: `pre_remove_side_effects` offers `drops: Vec<ItemStack>`
  only; `level_award_experience` is a server-level host method (`host/levels.rs:1883`), not on
  the `LevelRandomHost` the hook receives.
- `blocked(no-measured-light-level)` stands (jar level in registration code only).
- The scheduled-tick action is implemented, but no schedule source exists until step-on is
  expressible, so it is not exercisable in game this slice.

**TDD.** Red first (hosted run `50300269002`, GitHub-hosted): the three new runtime tests
(`sculxjaw_xp_steal…`, `sculxjaw_step_gate…`, `sculxjaw_inside_and_tick…`) fail against the
stub bodies while the 25 existing tests pass (`test result: FAILED. 25 passed; 3 failed`),
fmt EXIT:0; the ladder job fails and the e2e job is skipped by `needs: ladder`. (Two earlier
dispatch attempts were spent on pipeline/format failures, not on the tests: run
`50286263473` sat queued on the saturated Sengi pool and was cancelled, and runs
`50296988285`/`50298734381` failed `fmt --check` on the pushed snapshot before `cargo test`;
their diffs were applied verbatim.) Green after the implementation (hosted run
`50315813729`): unit **28/28 passed**, clippy `-D warnings` clean (0 warnings), fmt clean,
package built twice byte-identical, `check` + `fits` (`7ec3f5b made for`) EXIT:0, e2e main
PASS + EXIT:0, inverted SELFTEST FAIL + EXIT:1. The 4q-specific inversion
(`SELFTEST=sculxjaw`) was proven in the earlier hosted run `50301948824` attempt 2:
`FAIL: selftest: biting sculk_jaw asserted harmless but health went 20.0 -> 17.0
(selftest: must fail)` EXIT:1; the final run's inverted leg used the workflow's default
`SELFTEST=1` inversion (portal): `FAIL: selftest: filled cell was asserted air but reads
…otherside_portal[axis=x] (selftest, must fail)` EXIT:1.

**In game (hosted e2e, run `50315813729`, main PASS + EXIT:0).** Phase 4p now reads the jar
default: `sculk_jaw[biting=false,can_bite=true]` on bare placement (was `can_bite=false`
before the `default_state` carry). Phase 4q: `data get block` showed
`{id: "deeperdarker:sculk_jaw", experience: 0}` on a fresh jaw, `experience: 7` after
`data merge block`, and `experience: 0` again on a re-created block; the player's feet stood
at y=201.0 on the non-biting jaw and y=200.0 inside the biting one (the carried per-`biting`
collision table); in survival the biting jaw took health 20.0 → 17.0 (exactly one 3-point
entity-inside bite) while the stone control cell stayed 20.0 → 20.0. The XP-steal
differential is not claimed (blocked above). Two earlier e2e attempts on the README-rebuilt
bytes flaked at pre-existing legs (slice-10 berry pick, slice-14 lily_flower drop pickup) and
the final run passed them; the port's notes record the flakes, not a harness change.

**Package.** 0.1.17: **584,258 B**, SHA-256
`47f2e3ff3595f70ca336c049f3c5ac8b2c76c944186c983edb86124883ebbc00`, 1422 entries; built
twice on the runner byte-identical (`BUILD1_SHA256 == BUILD2_SHA256`, `BUILD_CMP=identical`);
`cargo horizon-mod check` CHECK_EXIT:0 and `fits --build 7ec3f5b…` FITS_EXIT:0; deployed by
`gh-slice.sh mirror` (`package-deployed.txt`) and `verify-sdk-package.py deeperdarker`
**1/1 verified**. The first 0.1.17 build (`583,859 B`, sha `fc9c89b1…`, run `50301948824`)
was superseded when the port README was committed to the test branch and the package
rebuilt (`584,258 B`): the package embeds the branch-root README, which `prepare` does not copy.

Visual: screenshots read-open 1 frame(s), sha256 75259dc2588b9ed9f3723b342a929c9cf781a33e30f3d7c6b4725b0e2f9c7154, verdict recorded, PNGs deleted

CI: backend=github (ROUTE_DECISION backend=github kind=full override=--backend (route said groundbox) on the dispatch that adopted push run 50301948824; final accepted run 50315813729 was a manual workflow_dispatch on ubuntu-24.04 after the README rebuild; an earlier sengi-queued dispatch 50286263473 was cancelled before any job ran); single backend ran: no other backend ran

## Slice 21 — gloomaze structure gate audit (no bump, audit-only complete)

**Changelog: none.** No code, content or package change: the delivered bytes stay 0.1.17 (584,258 B,
SHA-256 `47f2e3ff3595f70ca336c049f3c5ac8b2c76c944186c983edb86124883ebbc00`, 1422 entries). An
evidence-only slice is not a version, so nothing is bumped or published (no 0.1.18 was taken; main
carries 0.1.16 and the open PR carries 0.1.17).

**Gate evidence** (`ports/_shared/evidence/deeperdarker/gate-gloomaze-0.1.17.log`, exact commands and
outputs):
- The jar ships **16 `gloomaze` template NBTs** (`data/deeperdarker/structure/gloomaze/*.nbt`, the 16
  names = every combination of north/south/east/west; each 8x10x8, 640 blocks, fully dense, no
  `minecraft:jigsaw` block) and **one biome tag**
  (`tags/worldgen/biome/has_structure/gloomaze.json` -> `deeperdarker:overcast_columns`). It ships
  **no** `worldgen/structure`, `template_pool`, `structure_set` or `processor_list` entry for it
  (measured 0).
- Upstream v1.4.1 (`f7ba235d078411a1165a8cac184adfe0ccc8cebe`) has every registration commented out
  (`CustomStructures.GLOOMAZE`/`GLOOMAZE_PIECE`, `DDStructures.GLOOMAZE`, `DDStructureSets.GLOOMAZE`)
  and both `GloomazeStructure`/`GloomazePiece` class bodies sit inside `/* ... */`. The newest
  NeoForge branch (`neoforge-26.1`) keeps the same commented lines: an abandoned feature, not a
  v1.4.1 accident.
- The templates reference 7 `deeperdarker` block ids, all already declared in this port (gloomslate
  family slices 1/6, `lite_block` slice 11) plus `minecraft:warped_planks`/air: nothing new to carry.
- Signature derived for the record (as slice 2 did for the temple): `deeperdarker:gloomslate_bricks`
  occurs in every piece, **min 44** (max 111); `gloomslate` min 7; `cut_gloomslate_wall` min 24.
  `lite_block` (63 total) is absent from `none.nbt`, so it is not a universal signature.

**Decision: `blocked(no-gloomaze-structure-definition)`.** The brief's in-game assertion (`/place
structure deeperdarker:gloomaze` then a `ctl blocks` signature count) needs a structure definition
naming the templates; the artefact has none, and writing one ourselves (a jigsaw pool we design)
would ship a structure upstream deliberately disables. Natural generation would additionally stay
`blocked(dimension-otherside-code-job)` (the only biome named is an Otherside biome). The pin could
express a data-defined `minecraft:jigsaw` (ancient_temple precedent) and a native `StructureType`,
so if the owner decides to realize the abandoned feature the signature above is ready.

Visual: headless (no in-game leg ran this slice: the family is blocked(no-gloomaze-structure-definition), so no frame was captured), no frames, no visual claim

CI: backend=none (no CI dispatch this slice: evidence-only audit, no product bytes changed; the delivered 0.1.17 bytes keep acceptance run 50315813729)

## Slice 22 — warden/resonarium gear family (0.1.18)

**Changelog 0.1.18.** The warden/resonarium gear family from the coverage row
"warden gear / smithing templates / soul elytra / sonorous staff / ancient compass |
not ported": 24 items with their equipment assets, 25 recipes, 13 vanilla item-tag
merges and the `deeperdarker:scutes` tag, plus lang. No new native rule: the family is
carried content (vanilla `minecraft:smithing_transform` recipes and item components),
proven in game through the smithing table.

**Upstream derivation (authorised source route, recorded before code).** Shallow clone of
`KyaniteMods/DeeperAndDarker` at tag `v1.4.1` (commit `f7ba235d078411a1165a8cac184adfe0ccc8cebe`;
clone deleted after this record). Files read: `content/DDItems.java`,
`util/DDArmorMaterials.java`, `util/DDTiers.java`, `content/items/WardenArmorItem.java`,
`ResonariumArmorItem.java`, `SoulElytraItem.java`, `AncientCompassItem.java`,
`SonorousStaffItem.java`.

| piece | derived semantics |
|---|---|
| armor material | `ArmorMaterial` record: defense `{boots,leggings,chestplate,helmet}` warden `4/7/9/4`, resonarium `3/6/8/3`; enchantment value 18/10; equip sound netherite/diamond; repair `reinforced_echo_shard`/`resonarium`; toughness 4/2; knockback resistance 0.1/0; one layer `deeperdarker:<material>` |
| armor durability | `ArmorItem.Type.getDurability(mult)`: base 11/16/15/13 (helmet/chest/legs/boots) times 40 (warden) / 30 (resonarium) |
| warden tool tier | 2519 uses, speed 10, +5 attack damage, enchantment 18, repair `reinforced_echo_shard`, incorrect-for `#deeperdarker:incorrect_for_warden_tool` (the jar tag is empty) |
| resonarium tool tier | 1601 uses, speed 8.5, +3 attack damage, enchantment 11, repair `resonarium`, incorrect-for `#deeperdarker:incorrect_for_resonarium_tool` (empty) |
| item extras | `reinforced_echo_shard` rare + fire resistant; warden gear rare + fire resistant; `soul_elytra` durability 956, rarity uncommon, +3 armor on the chest slot, repairs with `soul_crystal`; `sonorous_staff` durability 320, rare; `ancient_compass` stacks to 1 |
| behaviours (not carried) | `WardenArmorItem.inventoryTick` clears blindness/darkness on the helmet wearer; `ResonariumArmorItem` refuses `#deeperdarker:resonarium_excludes` enchantments and is not table-enchantable; `SoulElytraItem` shows a boost cooldown; `SonorousStaffItem.releaseUsing` is the sonic boom; `AncientCompassItem.inventoryTick` tracks the nearest ancient temple (Otherside only) |

**Carried as content.**
- **Items (24)**: `warden_{helmet,chestplate,leggings,boots,sword,axe,pickaxe,shovel,hoe}`,
  `resonarium_{helmet,chestplate,leggings,boots,sword,axe,pickaxe,shovel,hoe}`,
  `reinforced_echo_shard`, `resonarium`, `resonarium_plate`, `soul_elytra`,
  `sonorous_staff`, `ancient_compass`. Each is its vanilla template's component set with
  the values above patched in: `minecraft:attribute_modifiers` (armor/toughness/knockback,
  attack damage), `minecraft:equippable` with the port's own `asset_id`,
  `minecraft:max_damage`, `minecraft:enchantable`, `minecraft:repairable`, and for the
  tools the template's `minecraft:tool` rules with the tier's speed and incorrect-for tag
  (swords keep vanilla's tier-free rules). `minecraft:item_model` and
  `minecraft:item_name` are overridden so the port's generated art and lang are what
  shows, not the template's.
- **Recipes (25)**: 18 `minecraft:smithing_transform` (9 warden from netherite, 9
  resonarium from diamond), the two template duplication recipes, `reinforced_echo_shard`,
  `resonarium_plate` (shapeless, `#deeperdarker:scutes`), `ancient_compass`,
  `sonorous_staff`, `soul_elytra`. Ingredients are the 26.3 plain-string form; the recipe
  unlock advancements are not carried, like every earlier slice's.
- **Tags**: the 13 vanilla item tags the jar adds family ids to (axes, chest_armor,
  cluster_max_harvestables, compasses, foot_armor, head_armor, hoes, leg_armor, pickaxes,
  shovels, swords, enchantable/durability, enchantable/equippable) merged as sorted
  unions; `deeperdarker:scutes` (`armadillo_scute`, `turtle_scute`); and the two empty
  `deeperdarker:incorrect_for_{warden,resonarium}_tool` block tags the tool rules name.
- **Assets (generated, 0 jar-derived bytes)**: one item model/texture per item
  (`gen_assets.py`, `--check` green), and per armor material an `equipment/<material>.json`
  with humanoid + humanoid_leggings layers and their generated 64x32 textures under
  `textures/entity/equipment/`.

**Deviations recorded.**
- The jar's per-piece trim item-model overlays (88 select-case models across the 8 armor
  pieces) are not carried: each armor item has one generated model. The equipment asset
  carries the worn layers (no `trim_overrides`).
- `ancient_compass`'s 32 state models, `sonorous_staff`'s charged/charging and
  `soul_elytra`'s broken models are simplified to one model each; the behaviours behind
  them are not carried.
- `WardenArmorItem.createAttributes` is applied to the leggings' properties upstream on
  top of the material's own modifiers; the port carries one material modifier set per
  piece plus the +5 % movement speed modifier (`deeperdarker:armor.warden`), which is the
  upstream intent without a double count.
- `resonarium` armor stays enchantable at 10 in the port; upstream's
  `isEnchantable=false`/exclusion tag are code behaviours not carried.
- The jar's own `resonarium_armor`, `sonic_weapon` and `dampens_vibrations` item tags are
  recorded-not-carried: only not-carried behaviours read them.

**TDD.** Red first (hosted run `50467481546`, GitHub-hosted push run on
`test/github-actions-deeperdarker` @ `00788bb2`): the new
`wardengear_census_matches_the_jar_inventory` test fails against the stub tables
(`test result: FAILED. 28 passed; 1 failed`, unit `EXIT:101`) while fmt is clean
(`EXIT:0`); the e2e job is skipped by the `needs: ladder` gate. An earlier push run
`50466280595` is not red evidence: it failed `fmt --check` on one over-long assert line
(fixed before the red run above).

**Green (hosted).** Run `50470185646` on `test/github-actions-deeperdarker` @ `a72d5548`
(the branch carries the port README because the package embeds it): ladder success —
fmt `EXIT:0`, unit **29/29 passed**, clippy `-D warnings` clean (0 warnings), package
built twice byte-identical, `check` + `fits` (`7ec3f5b made for`) `HOSTED_CHECK_EXIT=0`
`HOSTED_FITS_EXIT=0`. The first e2e attempt hit the known pre-existing slice-10
berry-pick flake (`FAIL: berry pick cleared the state but delivered no berry item`,
`EXIT:1`, before phase 4r) and the failed job was re-run; the second attempt passed:
main `PASS` + `EXIT:0` including the new wardengear phase, and the inverted
`SELFTEST=1` leg `FAIL: selftest: filled cell was asserted air but reads …otherside_portal[axis=x] (selftest, must fail)` + `EXIT:1`.

**Family inversion (hosted).** Run `50476873090` (manual `workflow_dispatch` with
`selftest_name=wardengear` on the same branch @ `a72d5548`): the main leg was PASS +
EXIT:0 again, and the inverted leg printed
`FAIL: selftest: warden smithing asserted the base unchanged but result is deeperdarker:warden_chestplate 1 (selftest: must fail)`
with `EXIT:1`, accepted by the workflow (`SELFTEST=wardengear inverted leg failed as
required (EXIT:1)`) — the result-id assertion is fail-capable.

**In game (hosted e2e, run `50470185646`, main PASS + EXIT:0).** Phase 4r on a placed
smithing table: `warden_upgrade_smithing_template` + `minecraft:netherite_chestplate` +
`reinforced_echo_shard` read `deeperdarker:warden_chestplate 1` in the result slot and
the take left slots 600-602 empty (all three consumed); the same for
`resonarium_upgrade_smithing_template` + `minecraft:diamond_chestplate` +
`resonarium_plate` -> `deeperdarker:resonarium_chestplate 1`. Worn in the chest slot,
`/attribute @s minecraft:armor get` read 9 and `armor_toughness` 4 for the warden
chestplate, then 8 and 2 for the resonarium one.

**Package.** 0.1.18: **631,486 B**, SHA-256
`9a2a0d89831a63b14ed9f35900d7a0ca52bc44b6a55181ad3277a46a52fb8466`, 1565 entries; built
twice on the runner byte-identical (`CMP_EXIT:0`), hosted `check`/`fits` `EXIT:0`,
deployed by `gh-slice.sh mirror` (`package-deployed.txt`) to
`ports/deeperdarker/deeperdarker.hmod`.

Visual: screenshots read-open 2 frame(s), sha256 a9cc495be9b4fed021830fb9c8c4e533ada73e4e94a5dff07c79e09beb630f26 (warden-smithing.png), 857a26a86112635dac4bb07e505e5d72278a0789c1650a9462c8dca3f403ebe0 (sculk-jaw.png), verdict recorded, PNGs deleted

The warden-smithing frame shows the "Upgrade Gear" smithing GUI with the three inputs filled and a dark chestplate in the result slot, matching the parsed `deeperdarker:warden_chestplate 1`; the sculk-jaw frame shows the jaw trio rig of the pre-existing phase, matching its parsed readbacks. No discrepancy between the frames and the parsed assertions.

CI: backend=github (ROUTE_DECISION backend=github kind=full for the accepted push-triggered run 50470185646 on ubuntu-24.04; the wardengear inversion run 50476873090 is a manual workflow_dispatch on the same branch); first tried groundbox -> failed: admission refused, capacity/backlog exhausted (active 13/10 queued 2/2); circle also failed: HTTP 403 on pipeline dispatch; fallback github

## Slice 23 — sonorous staff sonic boom (0.1.19)

**Changelog 0.1.19.** The `sonorous_staff`'s sonic boom from the warden-gear coverage row is
carried as one native rule: the staff is a `SonorousStaff` `ItemPart` (attached in `register`)
whose `use_duration` answers 72000 (used until let go), `use_animation` plays `UseAnim.BOW`, and
`release_using` runs the boom. On release it casts the eye-to-facing ray, stops at the first
occluding block, hurts every living entity in each scanned cell's 0.4-inflated box with the
upstream charge formula and quadratic drop-off, pushes it along the facing, starts a 20-tick
cooldown and wears the staff in the holding hand by one.

**Upstream derivation (source route, recorded before code).** Shallow clone of
`KyaniteMods/DeeperAndDarker` at tag `v1.4.1` (commit
`f7ba235d078411a1165a8cac184adfe0ccc8cebe`), file
`src/main/java/com/kyanite/deeperdarker/content/items/SonorousStaffItem.java` (read; clone
deleted after this record).

| piece | derived semantics |
|---|---|
| use | `use` starts the item use and consumes; `getUseDuration` 72000; `getUseAnimation` BOW |
| charge | `timeUsed = getUseDuration(stack, player) - timeCharged` |
| damage | `round(50 * (volume / 4.0 + 1) / (1 + 16 / exp(0.06 * timeUsed)))` |
| range | `min(80, round(4.5 * (2 * reverberation / 3.0 + 1) * ln(timeUsed + 1)))` |
| ray | `i in 0..range`, `scanVec = eyePos + facing * i`, block = int-cast of scanVec; `!isAir && canOcclude` stops |
| per cell | `AABB(pos).inflate(0.4)`, living entities except the player, `round(damage * (1 - 1/3 * (i/range)^2))` sonic-boom damage, push `facing * (1 - knockbackResistance)` |
| afterwards | boom sound, `hurtAndBreak(1)`, ITEM_USED stat, `getCooldowns().addCooldown(this, 20)` |
| enchantments | `volume` (max 4) and `reverberation` (max 3) from `DDEnchantments`, both on `#deeperdarker:sonic_weapon` (the jar ships both enchantment JSONs) |

**Carried and pinned.**
- The rule in `src/lib.rs` (`SonorousStaff`) and its pure logic in `src/runtime.rs`
  (`sonorous_time_used`, `sonorous_damage`, `sonorous_range`, `sonorous_cell_damage`,
  `look_vector`, `sonorous_scan_cell`, `sonorous_cell_box`, `sonorous_knockback`,
  `is_air_block`, constants `SONOROUS_*`), unit-tested with exact expected values
  (`sonorous_staff_formulas_match_the_upstream_source`,
  `sonorous_staff_geometry_matches_vanilla`).
- `volume`/`reverberation` are the jar's own enchantments and are not carried: their levels are
  pinned to 0 (`SONOROUS_VOLUME`/`SONOROUS_REVERBERATION`), recorded gap.
- Occlusion: the pin exposes no `canOcclude`; the rule stops on a non-air block whose state is a
  solid render (`is_solid_render`), the closest fact. Non-full occluders (slabs and the like)
  therefore do not stop it (deviation).
- Not carried: the staff's sound event, the ITEM_USED stat award, the client particle trail
  (`SONIC_BOOM` every other cell) and the `charged` custom-data model/glint; the staff keeps its
  one generated model (slice-22 deviation).

### Upstream defects fixed
- **Negative-coordinate truncation in the ray scan.** Upstream builds the scan block with
  `new BlockPos((int) scanVec.x, (int) scanVec.y, (int) scanVec.z)`; the Java cast truncates
  toward zero, so at negative coordinates a point at -0.5 falls in block 0 instead of -1 (the ray
  is off by one exactly in the negative quadrant). The port floors (`sonorous_scan_cell`), and
  the in-game lane at negative x proves the difference: at a 111-tick charge the golem's first
  overlapped cell is i=12 by floor (44 damage) versus i=13 by truncation (43), and the measured
  drop was exactly 44. Worth an upstream report only if asked.

**TDD.** Red first (hosted run `50493070709` on `test/github-actions-deeperdarker`): exactly the
new `sonorous_staff_formulas_match_the_upstream_source` failed (`test result: FAILED. 30
passed; 1 failed`, unit `EXIT:101`) while fmt stayed clean; an earlier compile-error attempt
and a two-test-failure attempt are not red evidence.

**Green (hosted).** Run `50495400074` attempt 2 on the same branch @ `ef018598`: ladder success
— fmt `EXIT:0`, unit **31/31 passed**, clippy `-D warnings` clean (0 warnings), package built
twice byte-identical, `check` + `fits` (`7ec3f5b made for`) `EXIT:0`; e2e job success: main leg
`PASS` + `EXIT:0` with the soundstaff line, and the inverted `SELFTEST=1` leg
`FAIL: selftest: filled cell was asserted air but reads …otherside_portal[axis=x] (selftest, must fail)`
+ `EXIT:1`. Attempt 1 failed the known pre-existing slice-10 berry-pick flake, and the earlier
run `50493613945` failed the wall assertion before the wall was moved onto the ray's z cell.

**In game (hosted e2e, run `50495400074` attempt 2).** In the negative-x lane at y 201: target
iron golem health 100.0 -> 56.0 (drop **44**, derived 44 from damage 49, range 21, first
overlapped cell i=12), off-axis control 100.0 -> 100.0, and behind a placed stone wall
56.0 -> 56.0. The frame `sonorous-staff.png` was read open (verdict below). The hold is the
harness's `ctl mouse right down` + 111 ticks + `up` (the same client press/release
`ctl use-item --hold` drives), not a separate use command.

**Family inversion.** Run `50534567801` (`workflow_dispatch` with `selftest_name=soundstaff` on
the same branch): the main leg was `PASS` + `EXIT:0` again, and the inverted leg printed
`FAIL: selftest: sonorous staff asserted no damage but target health went 100.0 -> 56.0 (selftest: must fail)`
with `EXIT:1`, accepted by the workflow as the required failure.

**Package.** 0.1.19: **637,621 B**, SHA-256
`1d366c2aaa8bbc12202d9adaea563b1f013e102bbfce9837b152b29887858bac`, 1565 entries; built twice on
the runner byte-identical (`BUILD_CMP=identical`), hosted `check`/`fits` `EXIT:0`, deployed by
`gh-slice.sh mirror` (`package-deployed.txt`) to `ports/deeperdarker/deeperdarker.hmod`.

Visual: screenshots read-open 3 frame(s), sha256 8c5db5dfd537b1f08c1b7784aa1530e916f686735eaaae4f8c585d05b6bdb514 (sonorous-staff.png), 40b51bffcc21f7dca316661f0bae414af2fbc260f37d9592d61c0f39676ff30e (warden-smithing.png), 1f91c96cb0325c74b04c2a326a35f15264c5305a35e58d5f99b74d06a17bce99 (sculk-jaw.png), verdict recorded, PNGs deleted

The sonorous-staff frame shows the crosshair on the target golem ahead with the off-axis
control golem to its left in the dusk arena and the staff slot selected in the hotbar, matching
the parsed target/control/behind-wall health lines; the warden-smithing frame shows the Upgrade
Gear GUI with all three inputs filled and a dark chestplate in the result slot, matching the
parsed `deeperdarker:warden_chestplate 1`; the sculk-jaw frame shows the jaw rig with its chat
readbacks. No discrepancy.

CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04 for run 50495400074; the family-inversion dispatch 50534567801 routes the same); single backend: no other backend tried

## Slice 24 — warden helmet effect clearing + resonarium enchant exclusion (0.1.20)

**Changelog 0.1.20.** Two remaining item behaviours of the gear family are
carried as native rules: the `warden_helmet`'s effect clearing
(`WardenArmorItem.inventoryTick`) and the resonarium armor's
enchantment exclusion (`ResonariumArmorItem.supportsEnchantment` /
`isEnchantable`), derived from the jar's class signatures and its
`#deeperdarker:resonarium_excludes` enchantment tag.

**Upstream derivation (jar signatures + data; no bytecode bodies read).**
`javap -p` on the 1.4.1 jar lists
`WardenArmorItem.inventoryTick(ItemStack, Level, Entity, int, boolean)` and
`ResonariumArmorItem.supportsEnchantment(ItemStack, Holder<Enchantment>)` +
`isEnchantable(ItemStack)`. The jar's
`data/deeperdarker/tags/enchantment/resonarium_excludes.json` is exactly
`[minecraft:protection, minecraft:blast_protection, minecraft:fire_protection,
minecraft:projectile_protection, minecraft:mending]`. The slice-22 upstream
source read (tag `v1.4.1`, `f7ba235`) recorded the same two behaviours in the
coverage table.

**Carried.**
- `inventory_tick` item rule on `deeperdarker:warden_helmet` (`WardenHelmet`
  in `src/lib.rs`): for a stack in the head armour slot (`103`,
  `inventory_tick`'s own numbering) it removes `minecraft:blindness` and
  `minecraft:darkness` from the acting player through
  `living.remove_effect` (`LivingEntity.removeEffect`'s pin path). The pure
  guard and effect list live in `runtime.rs` (`HEAD_ARMOR_SLOT`,
  `WARDEN_HELMET_CLEARED_EFFECTS`, `warden_helmet_covers_slot`,
  `warden_helmet_clears_effect`), unit-tested.
- The four `deeperdarker:resonarium_{helmet,chestplate,leggings,boots}` lose
  the `minecraft:enchantable` component (`isEnchantable` false; the pin's
  component-removal marker `"!minecraft:enchantable"`, emitted by
  `tools/carry_wardengear.py` and asserted by `tools/verify_wardengear.py`),
  so the enchanting table computes no offers for them.
- `get_enchantment_level` hook: on resonarium armor the excluded
  enchantment levels are set to 0 for every gameplay read (the pin's
  `GetEnchantmentLevelEvent` equivalent of `supportsEnchantment`), so a
  level the stack's component carries never takes effect.

**Blocked (pin).** The `/enchant` command refusal upstream gets from
`supportsEnchantment` has no pin surface: `EnchantCommand.enchant` at
`7ec3f5b` checks only `Enchantment.canEnchant`'s supported-items list and then
writes the stack's enchantment component
(`crates/horizon-client/src/game/administration/commands/effects.rs:37-59`);
no item-side hook runs on that path, and `ItemPart` offers no
enchant-application veto (`apply_enchantments` is the enchanting table only).
Recorded `blocked(no-item-enchant-application-veto)`; the harness logs the
applied command as an observation, not as an asserted refusal.

**Resolved in slice 36 (0.1.31, pin c666da0).** The pin now stamps
`hook:supports_enchantment` / `ItemPart::supports_enchantment` (NeoForge's
`IItemExtension.supportsEnchantment`), so the four resonarium pieces carry an
`EnchantVeto` part: the exclusion tag is refused and the `/enchant` refusal is
asserted (see the slice-36 section).

**TDD.** Red first (hosted run `50547363419` on
`test/github-actions-deeperdarker` @ `9249e76`): fmt `EXIT:0`, unit
`test result: FAILED. 31 passed; 2 failed` with exactly
`resonarium_armor_refuses_the_jars_exclusion_tag` and
`warden_helmet_clears_its_two_effects_only_from_the_head` failing against the
empty stub constants, unit `EXIT:101`; the e2e job is skipped by the
`needs: ladder` gate. Two other pushes (`50546103405`, `50548448839`) are
not red evidence: they failed `fmt --check` alone.

**Green (hosted).** Run `50572706214` on
`test/github-actions-deeperdarker` @ `64f30d78`: ladder success — fmt
`EXIT:0`, unit **33/33 passed**, clippy `-D warnings` clean (0 warnings),
package built twice byte-identical (`BUILD_CMP=identical`), `check` + `fits`
(`7ec3f5b made for`) `CHECK_EXIT=0` `FITS_EXIT=0`; e2e job success: main leg
`PASS` + `EXIT:0`, and the inverted `SELFTEST=1` leg
`FAIL: selftest: filled cell was asserted air but reads …otherside_portal[axis=x] (selftest, must fail)`
+ `EXIT:1`.

**In game (hosted e2e, run `50572706214`, main PASS + EXIT:0).**
- Warden helmet: `active_effects` read
  `[{duration: 3993, show_icon: 1b, id: "minecraft:blindness"}]` after
  `/effect give @s minecraft:blindness 200 0` with no helmet; with
  `deeperdarker:warden_helmet` in the head slot the same read answered
  `Found no elements matching active_effects`, and a darkness given while
  worn was gone on the next read too.
- Enchanting table (placed at 132 200 100, readback asserted): the
  resonarium chestplate in the input slot gave costs `[0,0,0]`; the diamond
  chestplate control gave `[1,3,3]`.
- Command observation (blocked, not asserted): `/enchant @s
  minecraft:protection 1` on the resonarium chestplate answered
  `Applied enchantment Protection I to Player92585's item`; the main-hand
  readback then carried `{"minecraft:enchantments": {"minecraft:protection": 4}}`.
- Exclusion read (the failure-capable leg): with that carried protection 4,
  10 magic damage took health `20.0 -> 10.0` (drop 10.000) exactly as the
  unenchanted resonarium chestplate (drop 10.000), while the diamond
  chestplate's protection 4 reduced the same hit to drop 8.400. All three
  pieces were read back as worn in the chest slot.

**Package.** 0.1.20: **640,874 B**, SHA-256
`82c242d28942eb4b65a4fa7551d46706eb4c75479c14eaf5c1d73ef9e13c3cdd`, 1565 entries;
built twice on the runner byte-identical, hosted `check`/`fits` `EXIT:0`,
deployed by `gh-slice.sh mirror` (`package-deployed.txt`) to
`ports/deeperdarker/deeperdarker.hmod`.

Visual: screenshots read-open 5 frame(s), sha256 591d5ea9a5dda68099ee16d4dd6c90caea793d56dd6b8691d7036c471ebb0051 (resonarium-enchant.png), 2aa1ca16134daaa5b6830ac7ca89e25c690ce083cfa5667fa789a2e6fa7fd4f7 (diamond-enchant.png), d7a24169fa650b303cee6a86de72da591ab2101b6804edb801972f09cf0925de (warden-smithing.png), 720e8830a748b68072bbfe95dfd78fe25ee8d754e1f29ec210443124f95c6dbc (sonorous-staff.png), de9276e3126a87afb93ececa217cec458c85095519fbfc043943332f76f9c652 (sculk-jaw.png), verdict recorded, PNGs deleted

The resonarium-enchant frame shows the Enchant GUI with the resonarium
chestplate in the input and all three offer rows empty, matching the parsed
`[0,0,0]`; the diamond-enchant frame shows the same GUI with three lit offers
for the diamond control; the warden-smithing, sonorous-staff and sculk-jaw
frames match their parsed readbacks (see `visual-50572706214.txt`). No
discrepancy.

CI: backend=github (ROUTE_DECISION backend=github kind=full); single backend: no other backend tried

## Slice 25 — soul elytra boost key (0.1.21)

**Changelog 0.1.21.** The soul elytra's boost, derived from upstream v1.4.1
`SoulElytraItem` / `SoulElytraBoostPacket`: the mod's own Controls key (rebindable,
default U) pressed while gliding with the soul elytra worn and off its 600-tick
cooldown gives the firework boost and starts that cooldown.

**Upstream derivation (v1.4.1 source, tag `f7ba235`).**
- `SoulElytraItem` is an `ElytraItem` (armour 3 on the chest, durability 956) with
  no boost logic of its own: its `inventoryTick` only shows the cooldown message on
  the client.
- `SoulElytraBoostPacket.handle` is the boost: with `soulElytraCooldown` at -1 it
  says so and stops; else, when the player `isFallFlying()`, the chest armour is the
  soul elytra and the item is not on cooldown, it spawns a `FireworkRocketEntity`
  attached to the player and adds the item cooldown (default 600 ticks, range
  -1..12000).
- The trigger is the client key `Keybinds.BOOST` (`key.deeperdarker.boost`, GLFW B).

**The pin gate (the hook the brief names).** `player_elytra_boost` exists at
`7ec3f5b` but is a **listen-only notice**: `contract: listen`, fields only
`player: u128` and `name: &'a str`
(`ports/_shared/sdk/7ec3f5b/crates/horizon-mod-vocab/generated/mod_api_generated.rs:14896-14901`),
fired from `crates/horizon-client/src/game/entities/fireworks.rs:324` (the dispatch in
`.../game/native_hooks/base.rs:2345`) *after* the rocket was launched and consumed.
It has no writable state, so it cannot trigger a boost, spawn the rocket or start the
cooldown. The attached rocket entity is not spawnable either: the pin's only
projectile spawn, `ProjectilesServerHost::spawn_projectile_from_rotation`, is
documented for thrown item projectiles (snowball, egg, pearl, potion, experience
bottle, wind charge, a registered mod thrown type).

**Carried (the closest supported API).** The pin can express the upstream trigger
and cost, so the port carries them instead of the hook:
- `KeyMappingsRegistrar::register_key_mapping` registers the Controls entry
  (`soul_elytra_boost`); the default is `key.keyboard.u`, not upstream's B, because
  Horizon binds B to its emote wheel (measured in a probe run: pressing B opened the
  wheel and `playing()` read false, alternating every press).
- The client half reads the click in `client_tick_post`
  (`ClientInputClientHost::consume_click`) and sends this mod's own play payload
  (`PayloadsClientHost::send_payload_to_server`).
- The server half is the payload handler (`PayloadRegistrar::play_to_server`): it
  checks `LivingRef::is_gliding`, the worn chest stack
  (`LivingRef::equipment(Chest)`) and `PlayerRef::has_item_cooldown`, then writes
  `PlayerRef::set_velocity` and starts
  `PlayerRef::set_item_cooldown(600)`.
- The pure rules live in `runtime.rs` (`SOUL_ELYTRA`, `SOUL_ELYTRA_COOLDOWN_TICKS`,
  `SOUL_ELYTRA_KEY`, `SOUL_ELYTRA_KEY_DEFAULT`, `SOUL_ELYTRA_PAYLOAD`,
  `rocket_boost`, `horizontal_speed`, `soul_elytra_boosts`), unit-tested.

**Deviation (recorded).** The boost is one tick of the pin's own rocket formula
(`fireworks.rs` `follow_own_player`: `v + look*0.1 + (look*1.5 - v)*0.5`) applied as
a velocity write instead of spawning a rocket entity: no rocket entity, particles or
sound. The trigger, the three conditions and the cooldown are upstream's. The -1
"disabled" config value and the client's equipped/cooldown messages are not carried.

**TDD.** Red first (hosted run `50580188152` on `test/github-actions-deeperdarker` @
`e117de8`): fmt `EXIT:0`; unit `test result: FAILED. 33 passed; 3 failed` with exactly
`soulelytra_boost_matches_the_pins_rocket_formula`,
`soulelytra_boosts_only_gliding_with_the_worn_elytra_off_cooldown` and
`soulelytra_horizontal_speed_ignores_fall` failing against the stub returns, unit
`EXIT:101`; the e2e job is skipped by the `needs: ladder` gate.

**Green (hosted).** Run `50595271526` (workflow_dispatch) on
`test/github-actions-deeperdarker` @ `f0cbc0a`: ladder success - fmt `EXIT:0`, unit
**36/36 passed**, clippy `-D warnings` clean (0 warnings, `EXIT:0`), package built
twice byte-identical (`BUILD_CMP=identical`), `check` `EXIT:0` and `fits`
(`7ec3f5b made for`) `EXIT:0`; e2e job success: default leg `PASS` + `EXIT:0` with
the 6-frame screenshot gate, and the inverted `SELFTEST=1` leg `EXIT:1` (the portal
inversion, as before).

**In game (hosted e2e, run `50595271526`, main PASS + EXIT:0).** Gliding is started
in survival (the pin's `guest_can_glide` refuses while flying) by holding jump while
airborne; the glide is proven against a plain fall of the same length: vy `-1.554`
falling vs `-0.246` gliding. Horizontal speed (`sqrt(vx^2+vz^2)`):
- soul elytra, boost key: drift `0.106` (no press) vs boost `+0.553` (0.610 -> 1.164);
- second press in the cooldown: `+0.034` over drift `0.020` (refused);
- third press: `+0.031` (refused);
- plain `minecraft:elytra` control: `+0.133` over drift `0.109` (not boosted).

The family inversion (`SELFTEST=soulelytra`, run `50596710901`, default leg `PASS` +
`EXIT:0`) failed as required: `FAIL: selftest: soul elytra asserted no boost but the
speed rose by 0.5509 over the drift 0.1226 (selftest: must fail)` + `EXIT:1`.

**Package.** 0.1.21: **644,717 B**, SHA-256
`1b94b72d2ad87e8f658da8e978e9b1ac33957956b0c22e4c73fc9e0b1f8bd701`, 1565 entries;
built twice on the runner byte-identical, hosted `check`/`fits` `EXIT:0`, deployed
by `gh-slice.sh mirror` (`package-deployed.txt`) to
`ports/deeperdarker/deeperdarker.hmod`.

Visual: screenshots read-open 6 frame(s), sha256 af027fe00b08ddcd4a89c2d978f805810c1216c509b1340b6742828aae8abb2e (diamond-enchant.png), 24958a383b9edfbdc753931fb6a23f3eb032f2b5333a0d95695bfb513f070c19 (resonarium-enchant.png), 905931953f14f7cb7939f9205cf355f1ca343516e6c899e700b73e8952dd2191 (sculk-jaw.png), a7ff985bd8ae316d1c21ae510b3ade3d424c0165b122c54cf348f61edc71a985 (sonorous-staff.png), 809724d089084063cd04bc52757f6c981404d5bf9090620b20a33f1e7685285b (soul-elytra-cooldown.png), 503276a44e94f2d7ad74653a208451be1540c56270fe5441c5c09a72e682c870 (warden-smithing.png), verdict recorded, PNGs deleted

The soul-elytra frame shows the player inventory with the worn soul elytra and its
cooldown overlay, matching the parsed cooldown state; the two enchant frames match
the parsed `[0,0,0]` and non-zero offer costs; the smithing, staff and jaw frames
match their parsed readbacks (see `ports/_shared/evidence/deeperdarker/visual-50595271526.txt`).
No discrepancy.

CI: backend=github (ROUTE_DECISION backend=github kind=full); first tried circle -> failed: HTTP 403 CircleCI pipeline dispatch failed for AdLf0208/deeperdarker; fallback github

## Slice 26 — resonarium armor takes no durability damage (0.1.22)

**Changelog 0.1.22.** The resonarium armor's no-durability rule from the gear coverage
row: `DeeperDarkerEvents.armorHurtEvent` zeroes every resonarium piece's
`ArmorHurt.newDamage`, carried at the pin's `armor_hurt` hook.

**Upstream derivation (v1.4.1 source, tag `f7ba235`).** Shallow clone of
`KyaniteMods/DeeperAndDarker` at tag `v1.4.1` (commit
`f7ba235d078411a1165a8cac184adfe0ccc8cebe`, deleted after this record), file
`src/main/java/com/kyanite/deeperdarker/DeeperDarkerEvents.java:223-231`:

| piece | derived semantics |
|---|---|
| `armorHurtEvent(ArmorHurtEvent)` | for every armor-map entry: if the slot's stack is an `ArmorItem` whose material is `DDArmorMaterials.RESONARIUM`, set `armorEntry.newDamage = 0` |

The four pieces are the ones `ResonariumArmorItem` registers (`DDItems` helmet/
chestplate/leggings/boots), so the port matches membership in
`runtime::RESONARIUM_ARMOR` rather than a material registry (the same four ids).

**The pin gate.** `armor_hurt` at `7ec3f5b` is a server global hook,
`contract = "cancel"`, `out = "cancel"`, whose `ArmorHurtEvent` carries
`entries: &mut Vec<ArmorHurt>`; each entry has `slot`, `stack`, `damage` and a
writable `new_damage` (`horizon-mod-vocab/src/hooks/armor_hurt.rs:15-22`,
`item/types.rs:76-92`, generated `ArmorHurtEvent` at
`generated/mod_api_generated.rs:15866`). The game applies Unbreaking after the value
and casts it to a whole number (`answered_wear`, `game.rs:786-795`), so 0 means no wear.

**Carried.**
- `runtime::armor_hurt_new_damage(id, damage)` returns 0 for the four resonarium
  pieces and vanilla's damage for everything else, unit-tested with exact values
  (`resonarium_armor_takes_no_durability_damage`).
- `Hooks::armor_hurt` walks `event.entries` and writes each entry's `new_damage`
  through that rule (no cancellation; other listeners and the game keep their
  behaviour).

**TDD.** Red first (hosted run `50602728696` on `test/github-actions-deeperdarker`
@ `f449f7d`): fmt `EXIT:0`; unit `test result: FAILED. 36 passed; 1 failed` with
exactly `resonarium_armor_takes_no_durability_damage` failing against the stub,
unit `EXIT:101`; the e2e job was skipped by the `needs: ladder` gate.

**Green (hosted).** Run `50605161310` on `test/github-actions-deeperdarker` @
`863de11`: ladder success - fmt `EXIT:0`, unit **37/37 passed**, clippy
`-D warnings` clean (0 warnings, `EXIT:0`), package built twice byte-identical
(`BUILD_CMP=identical`), `check` `EXIT:0` and `fits` (`7ec3f5b made for`)
`EXIT:0`; e2e job success: default leg `PASS` + `EXIT:0` (8-frame screenshot
gate), inverted `SELFTEST=1` leg `FAIL: selftest: filled cell was asserted air
but reads …otherside_portal[axis=x] (selftest, must fail)` + `EXIT:1`.

**In game (hosted e2e, run `50605161310`, main PASS + EXIT:0).** On a worn
resonarium chestplate one survival hit (`/damage @s 4 minecraft:mob_attack`,
reply `{"chat":["Applied 4.0 damage to …"],"ok":true}`) left the parsed inventory
readback at damage 0 (`max_damage` 480, `durability_left` 480 -> 480); the
diamond chestplate control under the same hit went 0 -> 1 (`durability_left`
528 -> 527). The port's rule is what makes the first leg stay; the control
proves the hit wears armor at all.

**Family inversion.** Run `50607245166` (`workflow_dispatch` with
`selftest_name=resonariumhurt` on the same branch @ `863de11`): default leg
`PASS` + `EXIT:0`; the inverted leg printed
`FAIL: selftest: resonarium armor asserted damage but it stayed 0 (selftest: must fail)`
+ `EXIT:1`, accepted by the workflow as the required failure.

**Package.** 0.1.22: **645,948 B**, SHA-256
`4bf4ace821e516bcf54dac518ed6c7b7336ebb72c4e0f276abc19c8cba0bcc65`, 1565 entries;
built twice on the runner byte-identical, hosted `check`/`fits` `EXIT:0`,
deployed by `gh-slice.sh mirror` (`package-deployed.txt`) to
`ports/deeperdarker/deeperdarker.hmod`.

Visual: screenshots read-open 8 frame(s), sha256 b6f8f3a116f963274810597b43cb51a659255ec200d611c623a4af854b191694 (diamond-enchant.png), 20797f7f69caf3942986f00e192ff2c8a2625ca9ae627866c3a7c7aff888ec6f (diamond-hurt.png), 3ed31f068bc740bb34a0435f5c7672b37ae576789b95eef47064250687a9c600 (resonarium-enchant.png), 5c8e4fea0129c0ef9c6f62e65ec592d7ad7390a24e28faf70e3c93690faba054 (resonarium-hurt.png), 6de2e54078aef79b87ca9918730fb9675a853c226d714b4caaf75d5794182cb6 (sculk-jaw.png), 669c8f84105c3071df18432e85511a7fae298dc6a2cacad28320edd255277918 (sonorous-staff.png), 4ab8cc8b47ce39110be379c49f567db9d2e70e17442b9dae215ecbf3d3d2f619 (soul-elytra-cooldown.png), 422696e2c491e5c58cbc2fbe0396ecd4e0140ccc30b1368e00743e5e70c496e7 (warden-smithing.png), verdict recorded, PNGs deleted

The two new frames show the inventory with the worn resonarium chestplate and no
durability bar under it, and the worn diamond chestplate after its hit; the six
pre-existing frames match their parsed readbacks (see
`ports/_shared/evidence/deeperdarker/visual-50605161310.txt`). No discrepancy.

CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried

## Slice 27 — resonarium armor quarters the post-armor hit (0.1.23)

**Changelog 0.1.23.** The resonarium armor's damage-reduction rule from the gear coverage row:
`DeeperDarkerEvents.livingDamageEvent` (v1.4.1) takes a quarter of a non-armor-bypassing hit's
post-armor damage per worn resonarium piece. It is carried at the pin's `living_damage_pre` hook
(NeoForge's `LivingDamageEvent.Pre`), with the worn count handed over by this same hit's
`armor_hurt` entries. The manual armor wear half of the upstream rule is blocked at that hook's
host and recorded below.

**Upstream derivation (v1.4.1 source, tag `f7ba235`).**
`src/main/java/com/kyanite/deeperdarker/DeeperDarkerEvents.java:206-219`:

| piece | derived semantics |
|---|---|
| guard | a hit whose source is in `#minecraft:bypasses_armor` returns unchanged |
| inputs | `incoming = event.getNewDamage()` (post-armor), `reduction = incoming / 4` (computed once) |
| loop | for every armor slot whose stack is an `ArmorItem` in `#deeperdarker:resonarium_armor`: `incoming -= reduction` and `stack.hurtAndBreak((int)(event.getOriginalDamage() / 2f), entity, slot)` |
| result | `event.setNewDamage(incoming)` — four pieces take none |

The jar's `data/deeperdarker/tags/item/resonarium_armor.json` values are exactly the four pieces
([`RESONARIUM_ARMOR`]).

**The pin gate (the hook the brief named).**
- `living_incoming_damage` is `LivingIncomingDamageEvent` (`cancel`, host level). Its
  `DamageContainer` is "an API-owned snapshot before any reduction"
  (`horizon-mod-vocab/src/hooks/entity_leave_level.rs`): at that point `new_damage` is the
  incoming value and no `Reduction::Armor` is recorded yet, so it does **not** expose the
  post-armor amount.
- `living_damage_pre` **is** `LivingDamageEvent.Pre` at this pin
  (`horizon-mod-vocab/src/hooks/living_damage_pre.rs`): after armor, enchantments and mob
  effects, `container` carries `original()` (pre-armor), `new_damage()` (post-armor) and each
  reduction so far, and `new_damage` is writable (`DamageContainer::set_new_damage`). This is the
  exact upstream event.
- Its host is `LevelRandomHost`, which cannot read the wearer's equipment
  (`LivingHost::living_equipment` is not in the `dyn LevelRandomHost` trait set, and the event
  carries no equipment) and cannot hurt armor (`LivingHost::living_hurt_and_break` likewise
  unreachable). The worn count therefore comes from the same hit's `armor_hurt` entries (they
  carry the stacks and the entity id and fire immediately before `damage_pre` inside
  `actually_hurt`), kept in a consumed static.

**Carried.**
- `runtime::resonarium_reduced_damage(incoming, pieces)` = `incoming - n * incoming / 4`,
  capped at the four armor slots; `runtime::resonarium_pieces(worn)` counts tag membership.
  Unit-tested with exact values (8 → 8/6/4/2/0 for 0..4 pieces).
- `Hooks::armor_hurt` keeps the slice-26 zeroing and records `(entity, count)`.
- `Hooks::living_damage_pre` consumes the handoff for the same entity and writes the
  reduced damage back. A bypassing hit never dispatches `armor_hurt` (the pin returns before
  `hurt_armor` when the hit bypasses armor), so the upstream guard is automatic.

**Blocked (pin write surface, with symbols).**
- `blocked(no-living-hurt-and-break-in-living-damage-pre)`: upstream's manual wear
  `stack.hurtAndBreak((int)(original / 2), entity, slot)` needs a living write. The
  `living_damage_pre` host has no `LivingHost` methods, and `armor_hurt` (which does get
  `ServerHost`) carries no hit damage. The durability half of the brief's assertion therefore
  cannot be made in game.
- Count-source deviations: a worn resonarium piece that would not wear (unbreakable, no damage
  component) is absent from the entries, and for mobs the pin dispatches `armor_hurt` only for
  the body slot. A player's four armor slots are exact.

**TDD.** Red first (hosted run `50612875177`, `test/github-actions-deeperdarker`): fmt
`EXIT:0`; unit fails to compile with E0425 on exactly `resonarium_reduced_damage` /
`resonarium_pieces`, `EXIT:101`; e2e skipped by the `needs: ladder` gate.
Green (hosted run `50620033237`, after one e2e re-run for the known slice-10 berry-pick flake):
fmt/clippy `EXIT:0`, unit **38/38 passed**, package built twice byte-identical,
`check`/`fits` `EXIT:0`, default e2e `PASS` + `EXIT:0`, inverted `SELFTEST=1` leg `EXIT:1`.

**In game (hosted e2e, run `50620033237`, main PASS + EXIT:0).** One 8-damage
`minecraft:mob_attack` hit each, health restored to 20 before each: bare drop **8.000**,
diamond chestplate (same 8 armor / 2 toughness) drop **6.464**, resonarium chestplate drop
**4.848** = exactly three quarters of the diamond one. (The brief's "three quarters of the
unarmored hit" is not the physical rule: armor reduces first, so the equal-armor diamond
chestplate is the differential.)

**Family inversion.** Run `50621959894` (`workflow_dispatch`, `selftest_name=resonariumreduce`):
default leg `PASS` + `EXIT:0`; inverted leg `FAIL: selftest: resonarium reduction asserted no
reduction but the drop fell from 6.464 to 4.848 (selftest: must fail)` + `EXIT:1`, accepted by
the workflow.

**Package.** 0.1.23: **648,017 B**, SHA-256
`537cfd00017553fb40752f32c2fec1e842772f7b8bfc53bb761a1b35c95fa25c`, 1565 entries; built twice on
the runner byte-identical, hosted `check`/`fits` `EXIT:0`, deployed by `gh-slice.sh mirror` to
`ports/deeperdarker/deeperdarker.hmod`.

Visual: screenshots read-open 9 frame(s), sha256 dd156a8e46707bf5becf962f7b1d5af4a0ef6862e9ea74251b0178b4b6df763c (diamond-enchant.png), d26c8b348cff1febaf57cf72c7c9c39fa74fe8efdda04b17a96e731fe36f2bc0 (diamond-hurt.png), ec6dac8bea24b630c910d6aef334bfeecd16e0c9054c15fade142ad35787d011 (resonarium-enchant.png), fa2f48eccd445d12bceb334484a16779d97ac4815df06e13ee1194c7b5d62bcb (resonarium-hurt.png), c2140e1ff6fb46255745c442b92e8edd8aa93a8853f9a312602c7a807c815cec (resonarium-reduce.png), f14a2bf7778ad7a5e00c7840f263c507d3c30a6730586605cdb496a9762d3ebd (sculk-jaw.png), 4f47f1df47172b74dfce968a438efb72ab5024d43af66a198db00a4d8f87464d (sonorous-staff.png), d147b2d1f9bd7c9b74029b36c88dd757ded35f5886111ee8001824ba8a18b470 (soul-elytra-cooldown.png), b8659238daf6aa920189796a17e4a7ea9d055fdd3c7e016b9c6156dfd4b3ac5d (warden-smithing.png), verdict recorded, PNGs deleted

The new resonarium-reduce frame shows the worn resonarium chestplate with the three
"Applied 8.0 damage" lines and a partly filled health bar, matching the parsed drops
8.000 / 6.464 / 4.848; the other frames match their parsed readbacks (see
`ports/_shared/evidence/deeperdarker/visual-50620033237.txt` and
`visual-50621959894.txt`). No discrepancy.

CI: backend=github (ROUTE_DECISION backend=github kind=full); single backend: no other backend tried

## Slice 28 — crystallized amber block entity + fossil rule (0.1.24)

**Upstream derivation (authorised source route, recorded before code).** Shallow clone of
`KyaniteMods/DeeperAndDarker` at tag `v1.4.1` (commit `f7ba235d078411a1165a8cac184adfe0ccc8cebe`,
the tag the licence gate already used; clone deleted after this record). Files read:
`src/main/java/com/kyanite/deeperdarker/content/blocks/CrystallizedAmberBlock.java`,
`.../content/blocks/entity/CrystallizedAmberBlockEntity.java`,
`.../DeeperDarkerEvents.java` (the break handler), `.../content/DDBlockEntities.java`,
`.../datagen/data/loot/DDChestLoot.java` and `.../datagen/assets/DDBlockStateProvider.java`.

| piece | derived semantics |
|---|---|
| placement state | `getStateForPlacement` sets the `FOSSILIZED` boolean from whether the item carries `minecraft:block_entity_data` |
| `onPlace` | a placed `FOSSILIZED` state over a different block schedules one 1-tick block tick |
| `tick` | `CrystallizedAmberBlockEntity.generateFossil(level, pos)` |
| guard | returns while `fossilizedEntity \|\| !loot.isEmpty()` |
| draw | `new XoroshiroRandomSource(pos.asLong()).nextFloat() < 0.2f` marks the block fossilized (a leech inside, no loot) |
| else | roll `deeperdarker:chests/crystallized_amber` once with ORIGIN = block centre; an empty roll also fossilizes, else `loot = list.getFirst()` |
| saved / synced | `saveAdditional` and `getUpdateTag` write `item` (the stack's `saveOptional`) and `leech`; `loadAdditional` reads both |
| break | no silk touch and fossilized: spawn a `sculk_leech` when a leech is inside, else `Block.popResource(loot)`; silk touch and fossilized: drop the amber item carrying `{item, leech}` and cancel |

**Carried as content (this slice).**
- The jar block's own `FOSSILIZED` boolean on the `crystallized_amber` declaration
  (`state_properties`; `carry_temple.py` emits it, `--check` green).
- The amber chest table `deeperdarker:chests/crystallized_amber` transformed to the 26.3
  loot shape (`carry_loot.py`, now 6 tables; `--check` green) and its four gloomsherd items
  (`brittle_gloomsherd`, `temple_gloomsherd`, `ward_gloomsherd`, `wayfinder_gloomsherd`)
  declared as plain items with generated art (`gen_assets.py --check` green, 891 files;
  `verify_loot.py` re-derives the amber table from the jar and checks every id it rolls).

**Native part (this slice).** `CrystallizedAmber` implements `BlockPart` + `BlockEntityPart`;
`Hooks::register` declares `deeperdarker:crystallized_amber` and attaches it.
`block_entity_ticks` makes it tick; `block_entity_tick` runs the fossil rule once (the guard,
the `fossilized` state gate, the Xoroshiro draw, one loot roll, the saved-nbt write);
`block_entity_update_tag` sends `{leech, item}` to clients; `on_destroyed_by_player` pops the
stored item on a player break; the global `Hooks::block_drops` clears the block's own carried
drop for a fossilized amber. Pure rules in `runtime.rs`: `block_pos_as_long`,
`XoroshiroRandom` (Java `XoroshiroRandomSource` over `Xoroshiro128PlusPlus`),
`amber_first_float`, `amber_is_leech`, `AMBER_LOOT_TABLE`, `AMBER_LEECH_CHANCE`. The
generator is pinned by the pin's jar-measured vector (`XoroshiroRandomSource(0)`: three
bounded draws then `nextLong` = 2160572957309072155, `horizon-core/src/random/worldgen/
oracle_tests.rs`), and the two e2e positions derive 0.165274918 and 0.737153709.

**Mechanism deviation (recorded).** Upstream runs `generateFossil` from the block's scheduled
tick, scheduled only for a placed `FOSSILIZED` state. This port runs the same guarded rule from
the block entity's own tick because the pin's `tick_block` host is a `LevelWriteHost` and the
loot roll (`LevelRef::roll_loot`) needs a `ServerHost`. The carried `fossilized` state gates the
rule exactly as upstream's tick gate does, and the saved/synced `leech`/`item` are the same.

**Blocked / not carried per piece (with symbols).**
- `blocked(no-entity-type-registration)` for the leech spawn: `deeperdarker:sculk_leech` is an
  entity type this pin cannot register (standing row), and neither `block_drops` nor
  `on_destroyed_by_player` is a spawn surface.
- Silk-touch data carry: the dropped amber item would carry `minecraft:block_entity_data`
  (`BlockItem.setBlockEntityData`); `block_drops` gets only a `LevelHost` (no item
  construction) and no stack-enchantment read, so a silk-touch break pops the stored item like
  the no-silk one. Recorded, not silently changed.
- `CrystallizedAmberBlockRenderer` and the item-data placement state: `not ported` (renderer;
  the placement half needs the item component route).
- Light level 1 (`lightLevel(state -> 1)`) stays `blocked(no-measured-light-level)`.

**TDD.** Red first (hosted run `50627770709` on `test/github-actions-deeperdarker`,
GitHub-hosted): fmt `EXIT:0`; unit `EXIT:101` with E0425 on exactly the new symbols
(`AMBER_LEECH_CHANCE`, `XoroshiroRandom`, `block_pos_as_long`, `amber_is_leech`); the e2e job
was skipped by the `needs: ladder` gate. Green (hosted run `50638415345`, branch head
`c9456bb`): fmt `EXIT:0`, unit **41/41 passed**, clippy `-D warnings` clean (0 warnings,
`EXIT:0`), package built twice byte-identical (`BUILD_CMP=identical`), `check` `EXIT:0` and
`fits` (`7ec3f5b made for`) `EXIT:0`; e2e job success: default leg `PASS` + `EXIT:0`
(10-frame screenshot gate), inverted `SELFTEST=1` leg
`FAIL: selftest: filled cell was asserted air but reads ...otherside_portal[axis=x]`
+ `EXIT:1`. Two e2e attempts before it failed on the pre-existing slice-10 berry-pick flake
(attempt 2) and on a silent `set -e` in the new vision-capture tail (attempt 3); the final
harness makes that tail non-fatal.

**In game (hosted e2e, run `50638415345`, main PASS + EXIT:0).** At `112 200 110` (first
float 0.165274918 < 0.2) `data get block` read `leech: 1b`; at `110 200 110` (0.737153709) it
read `leech: 0b`, `item.id: "minecraft:iron_ingot"`, `item.count: 1` after the single amber-table
roll; a survival break of that block (iron pickaxe) dropped exactly the stored
`minecraft:iron_ingot` (picked up; the cell read air). The block read back as
`deeperdarker:crystallized_amber[axis=y,fossilized=true]`.

**Package.** 0.1.24: **658,392 B**, SHA-256
`9c8339006b273c2aa5b55c3adb1c2afeba15c49e57afb3da3f211983eac2f863`, 1582 entries; built twice
on the runner byte-identical, hosted `check`/`fits` `EXIT:0`, deployed by `gh-slice.sh mirror`
to `ports/deeperdarker/deeperdarker.hmod`; `verify-sdk-package.py deeperdarker` **1/1 verified**.

Visual: screenshots read-open 10 frame(s), sha256 05a8f530875a1238ad6786dae8a2950a361e08bd8c4ae207bad51639388c39eb (amber-fossil.png; all ten hashes and verdicts in `ports/_shared/evidence/deeperdarker/visual-50638415345.txt`), verdict recorded, PNGs deleted

The amber frame shows the amber block plus the chat readbacks `1b`, `0b`,
`"minecraft:iron_ingot"` and `1`, matching the parsed assertions; the other nine frames match
their parsed readbacks. No discrepancy.

CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried


## Slice 29 — gloomslate pot block entity + one-slot container (0.1.25)

**Upstream derivation (authorised source route, recorded before code).** Shallow clone of
`KyaniteMods/DeeperAndDarker` at tag `v1.4.1` (commit `f7ba235d078411a1165a8cac184adfe0ccc8cebe`,
the tag the licence gate already used; clone deleted after this record). Files read:
`src/main/java/com/kyanite/deeperdarker/content/blocks/GloomslatePotBlock.java`,
`.../content/blocks/entity/GloomslatePotBlockEntity.java`, `.../content/DDBlockEntities.java`,
`.../content/recipes/GloomslatePotRecipe.java`.

| piece | derived semantics |
|---|---|
| saved state | `saveAdditional` writes the `PotDecorations` (`sherds`) and `item` (`saveOptional`); `loadAdditional` reads both |
| synced | `getUpdateTag` = `saveCustomOnly`; `getUpdatePacket` = the block entity data packet |
| container | `ContainerSingleItem.BlockContainerSingleItem`: one slot, `getTheItem`/`setTheItem`, all faces, insert gated by `canPlaceItem`, take allowed |
| `useItemOn` | empty pot, or same item and components below max: wobble POSITIVE, `Stats.ITEM_USED`, `consumeAndReturn(1, player)`, store or grow, insert sound (pitch `0.7 + 0.5 * fill`), 7 dust-plume particles, `setChanged`, BLOCK_CHANGE game event, SUCCESS |
| `useWithoutItem` | fail sound, wobble NEGATIVE, BLOCK_CHANGE game event, SUCCESS — it never takes the item out |
| `onRemove` | `Containers.dropContentsOnDestroy`: the stored stack spills |
| `playerWillDestroy` | a `#minecraft:breaks_decorated_pots` tool without the shattering-prevention enchantment sets `cracked=true` first |
| `getDrops` | dynamic `minecraft:sherds` when cracked, else the pot item with `copy_components` of `pot_decorations` |
| item round trip | `collectImplicitComponents` (`pot_decorations` + `container`), `applyImplicitComponents` (placement), `removeComponentsFromTag`, `getCloneItemStack` |
| `triggerEvent` | block event 1 sets `wobbleStartedAtTick` and `lastWobbleStyle` |
| other | projectile hit cracks and destroys; cracked sound type; comparator signal from the container; decoration hover text |

**Native part (this slice).** `GloomslatePot` implements `BlockPart` + `BlockEntityPart`.
`Hooks::register` declares the `deeperdarker:gloomslate_pot` block entity type, attaches the part,
and declares the block's one-slot container (`ModContainer { slots: 1, faces: all [0],
inputs: [0], outputs: [0], menu: None }`). `use_item_on` is upstream's insert: while the pot is
empty or holds the same stack below its max it inserts one item through the ITEMS capability
(the container host) in a transaction, consumes the hand in survival (creative keeps it), queues
the positive wobble block event, plays the insert sound and awards the `used` stat;
`use_without_item` returns SUCCESS with the fail sound, the negative wobble and the game event.
The item lives in the block entity's one container slot, which the game saves as `Items`. Pure
rules in `runtime.rs`: `PotStack`, `pot_accepts`, `pot_after_insert`, `pot_consumes_from_hand`.

**Blocked / not carried per piece (with symbols).**
- `blocked(no-block-event-receiver)`: the wobble's stored fields (`wobbleStartedAtTick`,
  `lastWobbleStyle`) need `triggerEvent`; the level block event is queued (expressible) but a mod
  block entity has no surface to receive it, and the pot renderer is not ported.
- `blocked(no-pot-decoration-source)`: the `sherds` decorations, the `pot_decorations`/`container`
  item components, the placement round trip and the sherd dynamic drop have no carried source
  (`GloomslatePotRecipe`'s custom recipe type has no pin loader, slice 7).
- `blocked(no-pre-break-state-write)`: `playerWillDestroy`'s `cracked=true` has no pre-break block
  state write for a player break at this pin.
- `not carried`: the dust-plume particles (no particle options built; the client half is not
  ported), the `getUpdateTag` client sync of the item, `getCloneItemStack`, the decoration hover
  text, the projectile crack and the cracked sound type.
- `not ported`: `GloomslatePotRenderer` / `GloomslatePotWithoutLevelRenderer` / the pottery-pattern
  textures (client renderer). The comparator signal rides the pin's generic mod-container signal.

**TDD.** Red first (hosted run `50644738262`, GitHub-hosted): fmt `EXIT:0`; unit `EXIT:101` with
E0422/E0425 on exactly the new symbols (`PotStack`, `pot_accepts`, `pot_after_insert`,
`pot_consumes_from_hand`); the e2e job skipped by the `needs: ladder` gate. Green (hosted run
`50659397829`): fmt `EXIT:0`, unit **43/43 passed**, clippy `-D warnings` clean (0 warnings,
`EXIT:0`), package built twice byte-identical (`BUILD_CMP=identical`), `check` `EXIT:0` and
`fits` (`7ec3f5b made for`) `EXIT:0`; e2e job success: default leg `PASS` + `EXIT:0`, inverted
`SELFTEST=1` leg `FAIL: selftest: filled cell was asserted air but reads
...otherside_portal[axis=x]` + `EXIT:1`. Ladder rounds in between: `50648062898` failed fmt on the
capability chain (diff applied verbatim), `50651313753` failed to compile (`use_item_on_block` is
not a `BlockPart` member - the Part hook is `use_item_on` - and `[vec![0]; 6]` needs `Vec: Copy`),
`50653910245` failed clippy `question_mark` on five `let ... else` blocks, `50656843518` had a green
ladder but the e2e failed at the hopper take (it clicked slot 0, a player-inventory slot: the pin
numbers the hopper's own slots 300-304).

**In game (hosted e2e, run `50659397829`, main PASS + EXIT:0).** A fresh pot at (142,200,102) read
`{x: 142, y: 200, z: 102, id: "deeperdarker:gloomslate_pot"}`; a survival use with one diamond read
`inventory_change: {minecraft:diamond: -1}` and `Items[0]` `{count: 1, Slot: 0b, id:
"minecraft:diamond"}`; an empty-hand click read `inventory_change: {}` and left `Items[0].id` the
diamond; a hopper under the pot pulled it (`Items[0]` diamond, the pot's `Items` gone) and its menu
returned it (`inventory` diamond 1); the untouched pot read no `Items` (`Found no elements matching
Items`) and delivered nothing; a hopper over it pushed an emerald in (`Items[0]` emerald); a
re-insert consumed the diamond again and breaking the pot dropped `{deeperdarker:gloomslate_pot: 1,
minecraft:diamond: 1}` with the diamond picked up.

**Package.** 0.1.25: **664,297 B**, SHA-256
`d5fc5d4c6acae4042e6eee7b96abdcb17c7ac521e25f0f22d6da64cf6fe936e9`, 1582 entries; built twice
on the runner byte-identical, hosted `check`/`fits` `EXIT:0`, deployed by `gh-slice.sh mirror`
to `ports/deeperdarker/deeperdarker.hmod`; `verify-sdk-package.py deeperdarker` **1/1 verified**.

Visual: screenshots read-open 11 frame(s), sha256 05368a53257fe34b6ad8a2d67ece92b98c80b5f611e48d327f19a7a5af4a1b43 (pot-container.png; all eleven hashes and verdicts in `ports/_shared/evidence/deeperdarker/visual-50659397829.txt`), verdict recorded, PNGs deleted

The pot frame shows the pot at the crosshair with the chat readbacks `Replaced 1 slot(s) at 144,
201, 102 with [Emerald]` and `144, 200, 102 has the following block data: {count: 1, Slot: 0b, id:
"minecraft:emerald"}`, matching the parsed hopper-insert assertion; the other ten frames match
their phases' parsed readbacks. No discrepancy.

CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried

## Slice 30 — sculk transmitter: blocked on use-hook player-state persistence (no bump)

**Gate (2026-12-21).** `licence-gate.py deeperdarker` exit 0 (GPL-3.0-only,
dispatchable); `dispatch-gate.py deeperdarker` exit 6 (ours on `main`: an
Update, never an Add). Registry at the gate: `mods/deeperdarker.toml` on
`main` carried the 0.1.24 record and PR #3412 (`submit/deeperdarker-0.1.25`)
was open; the PR has since merged, so `main` carries 0.1.25 and the release
`deeperdarker-0.1.25` holds the delivered asset. **0.1.26 remains unused.**

**Upstream derivation (authorised source route).** Shallow clone of
`KyaniteMods/DeeperAndDarker` at tag `v1.4.1`
(`f7ba235d078411a1165a8cac184adfe0ccc8cebe`; clone deleted after this record).
Files read: `content/items/SculkTransmitterItem.java`,
`content/data/Transmitter.java`, `network/UseTransmitterPacket.java`,
`content/DDDataComponents.java`, `content/DDItems.java`, `util/DDTags.java`,
`datagen/data/tags/DDBlockTagsProvider.java`,
`mixin/{Player,ServerPlayer,ContainerMenu}Mixin.java`,
`DeeperDarkerEvents.java`, `content/recipes/SculkTransmitterColoring.java`.

| piece | derived semantics |
|---|---|
| saved data | `Transmitter(Optional<GlobalPos> linked_pos, String saved_block = "empty")` on the item's own `deeperdarker:transmitter` component (persistent + network-synchronized) |
| `useOn` | unlinked: clicked block in `#deeperdarker:transmittable` links it ("linked" sound), else "not_transmittable" + FAIL; linked: `transmit(level, player, stack, clickedPos)` |
| `use` (air) | linked: `transmit(level, player, stack, null)`; unlinked: the item's own use |
| `transmit` | no link -> FAIL; crouching: re-link a transmittable click, else unlink; else `linkedLevel = server.getLevel(dimension)`, `canConnect` else "not_found" + FAIL; ENTITY_INTERACT game event; a `MenuProvider` BE opens its menu, else the block's `useWithoutItem`; sets `usingTransmitter`; SUCCESS |
| menu lifetime | `stillValid` returns true while `usingTransmitter` and a linked transmitter is held and the linked block's description id still matches (keeps the menu open at any distance); the container close clears the flag |
| keybind | `UseTransmitterPacket` (TRANSMIT key) asks the server to transmit with the offhand/first linked stack |

**Native half (written, then withdrawn).** `SculkTransmitter` as an `ItemPart`
(`use_on` / `use_item`), the carried `#deeperdarker:transmittable` and
`#deeperdarker:transmitter` tags, `max_stack_size = 1`, the `transmit` helper
(level, tag, saved-name match, block-entity menu) and pure `runtime.rs` rules
(`TransmitterLink::still_matches`, `TransmitAction`, `transmitter_action`).

**Measured: the acting player's state is restored after the click.** The hook
fires (proven by marker blocks it wrote into the world, which persist), the
transmittable tag resolves true for the chest, and the link is present when
read back *inside* the hook; it is gone at the next click. Five storage
routes, each measured on a hosted run:

| storage route | in-hook readback | at the next click |
|---|---|---|
| held stack, `ItemPlace::PlayerHand::edit` in a transaction | present | gone |
| held stack, `LivingRef::set_hand_item` | present | gone |
| player persistent data (plain `set_persistent_data`) | present | gone |
| player persistent data (inside a committed `host.transaction`) | present | gone |
| player attachment (`Holder::Player`, `AttachmentType`), survival | present | gone |

Runs (all ladder-green, e2e red at this phase): `50681835256`, `50712533316`,
`50744895356`, `50753661268`, `50767176732`, `50771215848`, `50780733749`
(e.g. run `50780733749`: probes `116=minecraft:obsidian 117=minecraft:diamond_block`).
World writes from the same hooks do persist (the pot slice's container insert is
green), so only the acting player's own state is restored:
**`blocked(no-use-hook-player-state-persistence)`**. The dimension-crossing
half additionally rides the standing `blocked(no-portal-cross-level-passage)`.

**TDD record.** Red first (hosted `50664630937`): fmt `EXIT:0`; unit `EXIT:101`
with E0422/E0425/E0433 on exactly the new symbols (`TransmitterLink`,
`transmitter_action`, `TransmitAction`); the e2e job skipped by the
`needs: ladder` gate. Green ladder on `50725719357`: 47/47 unit tests, clippy 0
warnings, package built twice byte-identical, `check`/`fits` `EXIT:0`.

**Not delivered.** No version bump and no product change: the tree is restored
to the delivered state (manifest/Cargo 0.1.25, the item declaration template-only,
the two tags removed, the e2e phase withdrawn, `verify_transmitter.py` removed)
and the delivered package is the published 0.1.25 asset again: **664,297 B**,
SHA-256 `d5fc5d4c6acae4042e6eee7b96abdcb17c7ac521e25f0f22d6da64cf6fe936e9`
(downloaded from release `deeperdarker-0.1.25` and hash-verified). The carry
`--check` tools and `gen_assets.py --check` are green on the restored tree.

Visual: headless (blocked(no-use-hook-player-state-persistence): no in-game leg can pass at this pin; probe runs measured the stored link lost after the click), no frames, no visual claim
CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried

## Slice 31 — doodad sign family: editor behaviour through the pin's sign templates (0.1.26)

**Upstream derivation (authorised source route).** Shallow clone of `KyaniteMods/DeeperAndDarker`
at tag `v1.4.1` (`f7ba235d078411a1165a8cac184adfe0ccc8cebe`; clone deleted after this record).
Files read: `content/DDBlocks.java` (the sign registrations and `WoodType`s),
`content/DDBlockEntities.java`, `content/blocks/entity/DDSignBlockEntity.java`,
`content/blocks/entity/DDHangingSignBlockEntity.java`.

| piece | derived semantics |
|---|---|
| block classes | **no `DoodadSignBlock` class exists at v1.4.1** (measured: 0 hits). The eight forms are vanilla `StandingSignBlock`/`WallSignBlock`/`CeilingHangingSignBlock`/`WallHangingSignBlock` registrations (`ofFullCopy` of the oak forms; the wall forms `lootFrom` the standing one) |
| block entities | `DDSignBlockEntity extends SignBlockEntity` and `DDHangingSignBlockEntity extends HangingSignBlockEntity`; **both only override `getType()`** |
| BE types | `deeperdarker:deeper_darker_signs` (the 4 non-hanging blocks) and `deeperdarker:deeper_darker_hanging_signs` (the 4 hanging blocks) |
| wood types | `DDBlocks.ECHO` and `DDBlocks.BLOOM` `WoodType`s. The jar's own resources ship the editor sprites under `assets/minecraft/textures/gui/...` (its wood ids are `minecraft:echo`/`minecraft:bloom`); this port names them `deeperdarker:echo`/`deeperdarker:bloom`, so its generated sprites live in its own namespace |
| conclusion | the family's whole behaviour (front/back text, colour, glowing flag, waxed bit, editor) is the pin's own sign block entity. The jar adds only two `getType()` overrides, which the port's one-template-per-block carry already covers |

**Carry shape.** The eight blocks were declared in slices 4-5 on the vanilla templates
(`minecraft:oak_sign` etc.) with `wood_type` naming this port's wood. This slice adds what was
missing: the editor backgrounds `assets/deeperdarker/textures/gui/signs/{echo,bloom}.png` and
`gui/hanging_signs/{echo,bloom}.png`, generated by `tools/gen_assets.py` (`--check` green; 0
jar-derived asset bytes), and the pure census `SIGN_WOOD_TYPES`/`sign_wood_type` with its unit
test (8 forms, the hanging forms pair with their standing forms, an unknown block is `None`).

**Measured harness fact (recorded in `tools/e2e.sh`).** On a remote game `ctl signedit X Y Z back`
ignores its side argument: the pin opens the side the player faces
(`SignBlockEntity.getSlotPlayerIsFacing`; `render_control.rs`: "The side is the one the player
faces"). Run `50845962773` measured it (typing after `signedit ... back` landed in the front).
The harness now stands north of the rotation=0 sign for the back edit and back south for the
dye legs.

**TDD.** Red first (hosted run `50796703202`): fmt `EXIT:0`; unit `EXIT:101` with E0425 on
exactly the new symbol (`sign_wood_type`); the e2e job skipped by the `needs: ladder` gate.
Green (hosted run `50928568618`, GitHub-hosted,
`ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04`): fmt `EXIT:0`, unit
**44/44 passed**, clippy `-D warnings` clean (0 warnings), package built twice byte-identical,
`check` `EXIT:0`, `fits` (`7ec3f5b made for`) `EXIT:0`; e2e job success: the default leg
`PASS` + `EXIT:0` (the sign phase places/reads back all 8 forms, edits the echo sign's front
(2 lines) and back (1 line) and reads them back with `data get block`, keeps the sides apart,
changes only the faced side with red dye + glow ink, waxes it with honeycomb after which an
empty-hand use no longer opens the editor while an unwaxed sign's does (text unchanged), and
edits the hanging and bloom signs), and the inverted `SELFTEST=sign` leg
`FAIL: selftest: front text asserted absent but reads ...` `(selftest: must fail)` + `EXIT:1`.
Intermediate runs: `50809521012`, `50829850764`, `50840148756`, `50845962773` (e2e red at the
back-side leg, harness cause above), `50921378560` (default green, generic `SELFTEST=1`
inversion because the push-triggered run carried the default input), `50926629340` (default
red on a pre-existing berry-pickup flake at x=110, off the launch platform; a floor was added
to that leg).

**Package.** 0.1.26: 667,070 B, SHA-256
`8ff55046c7be7f06355d734d8b9852561d0e00da108aa911c162fe7e2f151809`, 1586 entries (the four
editor sprites and the manifest's slice-31 sentence over 0.1.25's 1582 entries / 664,297 B).
Bumped because the product bytes changed.

Visual: screenshots read-open 12 frame(s), sha256 49e40378b536ada558fc46bddbb35be8255c3a75f4d5c34bb6bdf2ec88c037b6 (sign-editor; the other 11 hashes are in `ports/_shared/evidence/deeperdarker/visual-50928568618.txt`), verdict recorded, PNGs deleted
CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried

## Slice 32 — sonorous staff enchantments carried and read (0.1.27)

**Upstream derivation (authorised source route, recorded before code).** Shallow clone of
`KyaniteMods/DeeperAndDarker` at tag `v1.4.1`
(`f7ba235d078411a1165a8cac184adfe0ccc8cebe`, the tag the licence gate already used; clone
deleted after this record). Files read:
`src/main/java/com/kyanite/deeperdarker/content/items/SonorousStaffItem.java`,
`src/main/java/com/kyanite/deeperdarker/content/DDEnchantments.java`, and the jar's own
datagen output `data/deeperdarker/enchantment/{volume,reverberation}.json`,
`data/deeperdarker/tags/item/sonic_weapon.json`.

| piece | derived semantics |
|---|---|
| level read | `int volume = stack.getEnchantmentLevel(lookup.getOrThrow(DDEnchantments.VOLUME));` and the same for `REVERBERATION` |
| damage | `round(50 * (volume / 4.0 + 1) / (1 + 16 / exp(0.06 * timeUsed)))` — each volume level adds a quarter of the base 50 |
| range | `min(80, round(4.5 * (2 * reverberation / 3.0 + 1) * ln(timeUsed + 1)))` — each reverberation level adds two thirds to the range factor |
| `volume` definition | weight 5, max level 4, min cost `dynamic(10, 9)`, max cost `dynamic(45, 9)`, anvil cost 3, mainhand, supported items `#deeperdarker:sonic_weapon`; no effects (the staff's formula reads the level itself) |
| `reverberation` definition | weight 2, max level 3, min cost `dynamic(10, 8)`, max cost `dynamic(25, 8)`, anvil cost 2, mainhand, supported items `#deeperdarker:sonic_weapon`; no effects |
| `sonic_weapon` tag | `["deeperdarker:sonorous_staff"]` |

**Carry shape.** `tools/carry_wardengear.py` (reproducible, `--check` green, 69 files) now also
writes `data/deeperdarker/enchantment/{volume,reverberation}.json` and
`data/deeperdarker/tags/item/sonic_weapon.json` verbatim from the jar, plus the two
`enchantment.deeperdarker.*` lang keys. `tools/verify_wardengear.py` independently re-measures
that each port enchantment file equals the jar's, that `supported_items` is the carried tag,
that the tag names the declared `deeperdarker:sonorous_staff`, and that the port lang keys equal
the jar's.

**Native part.** `runtime::SONOROUS_VOLUME_ID` / `SONOROUS_REVERBERATION_ID` (the jar's ids) and
`runtime::sonorous_levels(entries)` (id → level, 0 when absent), unit-tested. At release,
`SonorousStaff::release_using` reads the held stack's `minecraft:enchantments` component (the
26.3 id → level compound), fills `ItemEnchantments`, and asks the pin's `enchantment_level_for`
host helper so `get_enchantment_level_for` listeners can adjust the levels before the
already-upstream formulas run.

**Measured pin fact.** `enchantment_level_for` does not pre-fill the enchantment set from the
stack (`dispatch_get_enchantment_level_for` returns early with no listener and never touches the
argument; the engine fills it only on the ordinary `get_enchantment_level` read path), so the
port fills it from the component itself first. The base `get_enchantment_level` hook is not part
of the `_for` dispatch, so mods listening there see the ordinary reads only.

**TDD.** Red first (hosted run `50962511766`, `test/github-actions-deeperdarker` at `76a6656`,
Sengi runner `sengi-basic-4-ubuntu-2404`): fmt `EXIT:0`; unit `EXIT:101` with E0425 on exactly
the new symbols (`SONOROUS_VOLUME_ID`, `SONOROUS_REVERBERATION_ID`, `sonorous_levels`); the e2e
job skipped by the `needs: ladder` gate. Green (hosted run `50968579744`, branch head `f64457a`,
Sengi): fmt `EXIT:0`, unit **45/45 passed**, clippy `-D warnings` clean (0 warnings), package
built twice byte-identical, `check`/`fits` (`7ec3f5b made for`) `EXIT:0`; e2e job success:
default leg `PASS` + `EXIT:0` (13-frame screenshot gate, `SHOT_GATE=PASS`), inverted
`SELFTEST=1` leg `FAIL: selftest: filled cell was asserted air but reads
...otherside_portal[axis=x]` + `EXIT:1`. Family inversion (hosted run `50972591599`,
`selftest_name=soundenchant`): default leg `PASS` + `EXIT:0`, inverted leg
`FAIL: selftest: volume 4 asserted the unenchanted 44 but dropped 87 (selftest: must fail)` +
`EXIT:1`, accepted by the workflow. Intermediate runs: `50944742256` (red attempt whose test
line was not rustfmt-clean), `50963182243` (fmt: import order), `50963817661` (clippy: unused
import; unit 45/45), `50964439839` (ladder and package green, e2e red on the harness's own
`100` vs `100.0` string compare of the healed golem), `50970906550` (soundenchant attempt whose
default leg hit the pre-existing resonariumreduce table-offer flake).

**In game (hosted e2e, run `50968579744`, main PASS + EXIT:0).** After the unenchanted boom
(44, control unchanged, wall stop), both golems were restored to 100 and the staff enchanted
with `volume 4`: the boom dropped the target by **87** (100.0 → 13.0; damage 98, range 21,
cell 12), control unchanged. A fresh staff with `reverberation 3` dropped **48**
(100.0 → 52.0; damage 49, range 64, cell 12), control unchanged. The `selftest_name=soundenchant`
inversion above proves the new assertion can fail.

**Package.** 0.1.27: **669,401 B**, SHA-256
`d4eb7edface6b6ed0d6890915f4d30f622803e4866ceff5a57856643b9b790e4`, 1589 entries; built twice
on the runner byte-identical, hosted `check`/`fits` `EXIT:0`, deployed by `gh-slice.sh mirror`
to `ports/deeperdarker/deeperdarker.hmod`; `verify-sdk-package.py deeperdarker` **1/1 verified**.
Bumped because the product bytes changed. Registry state at the gate: `main` carried 0.1.25 and
no `submit/deeperdarker-*` PR was open; 0.1.26 was delivered but never published, so 0.1.27
supersedes it (main → 0.1.27 when the orchestrator publishes).

Visual: screenshots read-open 13 frame(s), sha256 dd469cf5d5fa965fe98e56c6f7c560c5b8ef571d53956cd3dcca0917d9b11f0c (sonorous-enchant.png; all thirteen hashes and verdicts in `ports/_shared/evidence/deeperdarker/visual-50968579744.txt`), verdict recorded, PNGs deleted

The new sonorous-enchant frame shows the staff in hand, the two golems on the lane, and the
chat readbacks "Modified entity data of Iron Golem", "Replaced 1 slot(s) … with [Sonorous
Staff]" and "Applied enchantment Reverberation III to Player05022's item", matching the parsed
reverb-3 leg (drop 48) and the earlier volume-4 leg (drop 87); the other twelve frames match
their phases' parsed readbacks. No discrepancy.

CI: backend=sengi (ROUTE_DECISION backend=sengi kind=full runner_label=sengi-basic-4-ubuntu-2404); single backend: no other backend tried

## Next slice

The crystallized amber's silk-touch data carry: slice 28 recorded
`blocked`-shaped reasons (no tool read, no item construction) but the pin's
`BlockDropsEvent` carries `tool: Option<&ItemStack>` and writable `drops` at
7ec3f5b, and this slice's `stack_enchantments` helper reads a stack's
enchantments. Carry silk touch: on a fossilized amber break with a
silk-touch tool, replace the drop with the amber item carrying
`minecraft:block_entity_data` = the saved `{item, leech}` compound, so a
placed-back amber restores its stored item (the slice-28 fossil rule then
reads it as already-populated). In-game assertion: place a fossilized amber
with a stored item at a fixed position, mine it in survival with a
silk-touch iron pickaxe, `data get entity @s SelectedItem` (or the picked-up
inventory slot) must carry `minecraft:block_entity_data` with the same
`item.id`/`leech`, then place it back and `data get block` must read the
restored `item`/`leech`; the same break without silk touch must still pop
the stored item as today. Re-derive the exact `ItemDrop` component symbols
at the gate before choosing the piece.


## Slice 33 — crystallized amber silk-touch data carry (0.1.28)

**Upstream derivation (authorised source route, recorded before code).** Shallow clone of
`KyaniteMods/DeeperAndDarker` at tag `v1.4.1`
(`f7ba235d078411a1165a8cac184adfe0ccc8cebe`; clone deleted after this record). Files read:
`src/main/java/com/kyanite/deeperdarker/DeeperDarkerEvents.java` (the break handler),
`content/blocks/CrystallizedAmberBlock.java`, `content/blocks/entity/CrystallizedAmberBlockEntity.java`,
and the jar's `data/deeperdarker/loot_table/blocks/crystallized_amber.json`.

| piece | derived semantics |
|---|---|
| silk read | `boolean silktouch = player.getMainHandItem().getEnchantmentLevel(SILK_TOUCH) > 0` |
| no silk + fossilized | spawn a `sculk_leech` when a leech is inside, else `Block.popResource(loot)` |
| silk + fossilized | build `{item: loot.saveOptional, leech: hasLeech}`, `BlockItem.setBlockEntityData(stack, amber type, tag)` (which adds `id`), `Block.popResource(stack)`, `level.removeBlock`, `event.setCanceled(true)` |
| silk + not fossilized | nothing special: the block's own loot table runs |
| block loot table | one pool gated on `minecraft:match_tool` with `minecraft:silk_touch` >= 1, dropping the amber block |

**Native part (this slice).** `Hooks::block_drops` now branches through the pure rule
`runtime::amber_break_action(fossilized, silk_touch)` (`Block` / `Stored` / `SilkData`):
`Stored` keeps clearing the block's own drop (the stored item pops in
`on_destroyed_by_player`), and `SilkData` replaces the amber drop with the amber item carrying
`minecraft:block_entity_data` = the block entity's saved `{item, leech}` plus `id =
"deeperdarker:crystallized_amber"` (the `amber_data_patch` shape `BlockItem.setBlockEntityData`
writes). `on_destroyed_by_player` pops nothing under a silk-touch tool (upstream's branch is an
else-if). The tool's silk-touch level comes from its `minecraft:enchantments` component through the
slice-32 `stack_enchantments` helper and `runtime::has_silk_touch` (`SILK_TOUCH_ID` is the vanilla
id). `AMBER_ITEM` is resolved at registration because a `block_drops` level host is read-only and
cannot name an item.

**Measured pin facts.** `BlockDropsEvent` carries `tool: Option<&ItemStack>` and a writable
`drops: &mut Vec<ItemDrop>` at 7ec3f5b (`mod_api_generated.rs:15973`); `OnDestroyedByPlayerEvent`
carries the tool too. A mod item's `minecraft:block_entity_data` payload is loaded into the placed
block entity by the pin's own placement path (`game/blocks/block_items.rs` daily test
`a_mod_block_entity_rides_its_item_through_the_game`: the payload needs its `id`, is loaded into the
new block entity, and `x`/`components` are not carried).

**Placement state still blocked.** `CrystallizedAmberBlock.getStateForPlacement` sets `fossilized`
from the item's `block_entity_data`, but the pin's `PlacementContext` carries only the `ItemKey`
(`world/snapshots.rs`), not the stack's components, so a placed-back amber reads
`fossilized=false` (the restored `item`/`leech` are unaffected: the fossil rule's guard reads them
first).

**TDD.** Red first (hosted run `50978431485`, Sengi): fmt `EXIT:0`; unit `EXIT:101` with
E0425/E0433 on exactly the new symbols (`SILK_TOUCH_ID`, `has_silk_touch`, `AmberBreak`,
`amber_break_action`); the e2e job skipped by the `needs: ladder` gate. Green (hosted run
`51003499309`, GitHub-hosted, `ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04`):
fmt `EXIT:0`, unit **46/46 passed**, clippy `-D warnings` clean (0 warnings), package built twice
byte-identical, `check` `EXIT:0`, `fits` (`7ec3f5b made for`) `EXIT:0`; e2e job success: default leg
`PASS` + `EXIT:0` (13-frame screenshot gate, `SHOT_GATE=PASS`), inverted `SELFTEST=1` leg
`FAIL: selftest: filled cell was asserted air but reads ...otherside_portal[axis=x]` + `EXIT:1`.
Family inversion (hosted run `51006933111`, `selftest_name=ambersilk`, GitHub-hosted): default leg
`PASS` + `EXIT:0`; inverted leg
`FAIL: selftest: silk-touch drop asserted without block_entity_data but carries it (selftest: must fail)`
+ `EXIT:1`, accepted by the workflow. Intermediate runs: `50979962591` (fmt diff on two hand-wrapped
lines), `50980656259` (E0608: `BlockPos` is a struct, not an array), `50984919981` (e2e red on the
pre-existing berry-pick flake), `50987488859` (e2e red: the place-back target was under the player
and the place refused), `50990751473` (the e2e job starved of a GitHub runner for 3 h; cancelled and
re-dispatched on Sengi), `50991334772` (e2e red in the pot phase: the tp to the pot rig did not take
after the amber phase), `50997482796` (the first `selftest_name=ambersilk` attempt: its default leg
read the selected slot before the select synced; re-run reading the saved inventory instead),
`51000512029` (e2e red on the pre-existing resonarium-quarter flake, now retried in the harness).

**In game (hosted e2e, run 51003499309, main PASS + EXIT:0).** The no-silk leg is unchanged (the
stored `minecraft:iron_ingot` dropped on the break). The silk leg: the amber re-placed at
[110,200,110] stored `minecraft:iron_ingot` with `leech 0b`; a survival break with a silk-touch iron
pickaxe dropped exactly one `deeperdarker:crystallized_amber` and none of the stored item; the
picked-up stack carried
`minecraft:block_entity_data: {leech: 0b, item: {count: 1, id: "minecraft:iron_ingot"}, id: "deeperdarker:crystallized_amber"}`
and the same in the hotbar; placed back at [108,200,110]
(`deeperdarker:crystallized_amber[axis=y,fossilized=false]`, the placement state blocked as
recorded), `data get block` read `item.id "minecraft:iron_ingot"` and `leech 0b`, the same pair.

**Package.** 0.1.28: **671,853 B**, SHA-256
`a3d1d319ed9fed3523bad54c4d4fe4005b05ecf4756c7f1769813ad2145aad99`, 1589 entries; built twice on
the runner byte-identical, hosted `check`/`fits` `EXIT:0`, deployed by `gh-slice.sh mirror` to
`ports/deeperdarker/deeperdarker.hmod`; `verify-sdk-package.py deeperdarker` 1/1 verified. Bumped
because the product bytes changed.

Visual: screenshots read-open 13 frame(s), sha256 c03cd51e059e221ae1158da5061aa27844278e89687ce7982e34a9c48f79c5f9 (amber-fossil.png; all thirteen hashes and verdicts in `ports/_shared/evidence/deeperdarker/visual-51003499309.txt`), verdict recorded, PNGs deleted

CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried

## Slice 34 — crystallized amber placement state from the carried item (0.1.29)

**Gate.** `licence-gate.py deeperdarker` exit 0 (`GPL-3.0-only status=pending -> dispatchable`);
`dispatch-gate.py deeperdarker` exit 6 (`registry -> OURS on main (status=pending): publish an
Update, never an Add`). Registry `main` head at the gate: `deeperdarker` 0.1.27, no open
`submit/deeperdarker-*` PR; delivered package 0.1.28 (671,853 B, `a3d1d319…`). This slice
publishes nothing and opens no PR.

**Upstream derivation.** Slice 28's recorded read of `KyaniteMods/DeeperAndDarker` v1.4.1
(`CrystallizedAmberBlock.getStateForPlacement`): `FOSSILIZED` is set from whether the placed
item carries `minecraft:block_entity_data`. The jar's own files were re-read this slice:
`assets/deeperdarker/blockstates/crystallized_amber.json` (one `""` variant, no state-specific
model) and `data/deeperdarker/loot_table/blocks/crystallized_amber.json` (one pool gated on
`minecraft:match_tool` with `minecraft:silk_touch >= 1`, dropping the amber block).

| piece | derived semantics |
|---|---|
| placement state | `getStateForPlacement` sets FOSSILIZED from the item's `block_entity_data` |
| pin route | `PlacementContext` carries only the `ItemKey` (`world/snapshots.rs`), so `state_for_placement` cannot read the stack; `ItemPart::on_block_placed_by` carries `stack: &ItemStack`, `placer`, `pos`, `state`, `face`, `click`, runs after the final state and the stack block-entity data are applied, and only for Parts attached to the stack's item (`mod_api_generated.rs:19140`) |
| write | `ServerHost::set_block_property(pos, "fossilized", "true")` (`BlockStatesServerHost`, `Level.setBlock` UPDATE_ALL; the block entity stays) |

**Native part.** `runtime::BLOCK_ENTITY_DATA_ID` and
`runtime::amber_placed_fossilized(component_ids)` (unit-tested: no components, an unrelated
component, the data component alone, the data component beside another). `stack_component_ids`
reads a stack's component-patch keys, and the amber item's `ItemPart for CrystallizedAmber`
`on_block_placed_by` sets the property when the patch carries the component and the block at
`pos` is the amber. The Part is attached in `Hooks::register` (`r.item_part(amber_item,
CrystallizedAmber)`); the block entity Part keeps running the fossil rule.

**TDD.** Red first (hosted run `51016237366`, Sengi): fmt `EXIT:0`; unit `EXIT:101` with E0425 on
exactly the new symbols (`BLOCK_ENTITY_DATA_ID`, `amber_placed_fossilized`, 7 errors); the e2e job
skipped by the `needs: ladder` gate. Green (hosted run `51018447505`, Sengi,
`ROUTE_DECISION backend=sengi kind=full runner_label=sengi-basic-4-ubuntu-2404`): fmt `EXIT:0`,
unit **47/47 passed**, clippy `-D warnings` clean (0 warnings), package built twice
byte-identical, `check` `EXIT:0`, `fits` (`7ec3f5b made for`) `EXIT:0`; e2e job success: default
leg `PASS` + `EXIT:0` (14-frame screenshot gate, `SHOT_GATE=PASS`), inverted `SELFTEST=1` leg
`FAIL: selftest: filled cell was asserted air but reads ...otherside_portal[axis=x]` + `EXIT:1`.
Family inversion (hosted run `51021416140`, `selftest_name=amberplace`, Sengi): default leg
`PASS` + `EXIT:0`; inverted leg
`FAIL: selftest: placed amber asserted not fossilized but reads fossilized=true (selftest: must fail)`
+ `EXIT:1`, accepted by the workflow. Intermediate runs: `51015418872` (fmt diff on the test's
long assertion line), `51017482543` (clippy `iter_kv_map` on the component-id collect).

**In game (hosted e2e, run 51018447505, main PASS + EXIT:0).** The silk-touch amber placed back
at [108,200,110] read
`deeperdarker:crystallized_amber[axis=y,fossilized=true]` (slice 33 read false); a plain amber
(no carried data) placed at [114,200,110] read `[axis=y,fossilized=false]`; a second survival
silk-touch break of the placed-back amber reported `block_before
deeperdarker:crystallized_amber[axis=y,fossilized=true]`, `drops {crystallized_amber: 1}` and
`picked_up {crystallized_amber: 1}`, and the picked-up stack carried
`minecraft:block_entity_data: {leech: 0b, item: {count: 1, id: "minecraft:iron_ingot"}, id: "deeperdarker:crystallized_amber"}`.
The plain amber's `fossilized=false` is the differential that the state comes from the item data,
not from placement alone.

**Package.** 0.1.29: **673,204 B**, SHA-256
`90b8a3822d5f05d9fd312b6a90b35608e53600d695e8f5e1eb7e03c8c268b1d5`, 1589 entries; built twice
on the runner byte-identical (`BUILD_CMP=identical`), hosted `check`/`fits` `EXIT:0`, deployed by
`gh-slice.sh mirror` to `ports/deeperdarker/deeperdarker.hmod`; `verify-sdk-package.py
deeperdarker` **1/1 verified**. Bumped because the product bytes changed (0.1.28 stays queued).

Visual: screenshots read-open 14 frame(s), sha256 82894da8b6feff78e67c172550e34304003e4d17c75fc392e524dc64dd6b7ba9 (amber-placement.png; all fourteen hashes and verdicts in `ports/_shared/evidence/deeperdarker/visual-51018447505.txt`), verdict recorded, PNGs deleted

CI: backend=sengi (ROUTE_DECISION backend=sengi kind=full runner_label=sengi-basic-4-ubuntu-2404); single backend: no other backend tried

## Slice 35 — ancient vase: jar loot table, tool gate, silk gate, experience (0.1.30)

**Gate.** `licence-gate.py deeperdarker` exit 0 (`GPL-3.0-only status=pending -> dispatchable`);
`dispatch-gate.py deeperdarker` exit 6 (`registry -> OURS on main (status=pending): publish an
Update, never an Add`). Registry `main` head at the gate: deeperdarker 0.1.29 (dispatch state;
the 0.1.29 snapshot/changelog were left untouched); this slice opens no submission request and
publishes nothing. Delivered package at the gate: 0.1.29 (673,204 B, `90b8a382…`).

**Upstream derivation (recorded by the slice).** `AncientVaseBlock` at v1.4.1 is a
`FallingBlock` + `SimpleWaterloggedBlock` with DEEPSLATE properties and a three-box shape, and
its `getExpDrop` draws `nextInt(0, 4)`; the jar has **no vase block entity** (the earlier
`decorated_pot`-template declaration and its invented item slot were a placeholder, now gone).
The jar files re-read: `assets/deeperdarker/blockstates/ancient_vase.json` (one `""` variant) and
`data/deeperdarker/loot_table/blocks/ancient_vase.json` (a silk-touch `match_tool` pool naming
the vase, then two weighted pools of loot).

| piece | derived semantics |
|---|---|
| block class | `FallingBlock` + `SimpleWaterloggedBlock`; `strength(2, 6)` copied from deepslate; three joined boxes |
| experience | `getExpDrop` = `nextInt(0, 4)`, whatever the tool |
| loot table | pool 1: the vase, gated on silk touch >= 1; pools 2-3: weighted loot (empty weight 20, sand 11, string 10, ...), never the vase |
| block entity | none |

**Carry shape.** `tools/carry_temple.py` declares the vase on the plain waterlogged
`mangrove_roots` template and overrides its own shape/collision (three boxes), hardness 2.0,
explosion resistance 6.0, `requires_tool`, decorated-pot sounds and no occlusion; the jar's
block loot table is carried by `tools/carry_loot.py` (`BLOCK_TABLES = ["ancient_vase"]`) and
`tools/verify_loot.py::check_vase` re-derives every pool entry and silk gate from the jar and
checks that every rolled id is declared.

**Native part.** `runtime::VASE_EXPERIENCE_BOUND` (4) and `runtime::vase_experience(pos)`:
`floor(first Xoroshiro float of block_pos_as_long(pos) * 4)`, unit-tested with pinned values
([112,200,110] → 0, [110,200,110] → 2, [130,200,102] → 1) and a spread check reaching all four
values. `AncientVase` implements `BlockPart::exp_drop` returning that amount, and
`Hooks::register` attaches it to `deeperdarker:ancient_vase`.

**Recorded deviation (experience source).** Upstream draws the 0-3 from the level's random
stream; the pin's `exp_drop` Part carries the answer but lends no random source, so the draw is
seeded from the block position with the slice-28 Xoroshiro generator (jar-anchored). The 0-3
spread holds; a repeated break of one position gives the same amount.

**Blocked / not carried per piece (with symbols).**
- `blocked(no-falling-waterlogged-template)`: the `FallingBlock` half. No pin template is both
  falling and waterlogged without scaffolding's distance rules, so the vase keeps the
  waterlogged interface on a plain template. The pin does expose a `Falling` surface
  (`horizon-mod-vocab/src/game.rs`: "What a mod's falling block does when it lands and when it
  hits") for the next slice to re-derive.
- `blocked(no-entity-type-registration)`: the fake-vase mob spawn.

**TDD.** Red first (hosted run `51035278536`, head `4c8ec6d`, Sengi): fmt `EXIT:0`; unit
`EXIT:101` with E0425 on exactly `VASE_EXPERIENCE_BOUND` and `vase_experience`; the e2e job
skipped by the `needs: ladder` gate. Intermediate `51038865919` (head `b629558`, Sengi): the
`fmt --check` step failed; e2e skipped. Green (hosted run `51040113225`, head `bd763172`,
Sengi, `ROUTE_DECISION backend=sengi kind=full runner_label=sengi-basic-4-ubuntu-2404`):
fmt `EXIT:0`, unit **48/48 passed**, clippy `-D warnings` clean (0 warnings), package built
twice byte-identical (`BUILD_CMP=identical`), `check` `EXIT:0`, `fits` (`7ec3f5b made for`)
`EXIT:0`; e2e job success: default leg `PASS` + `EXIT:0` (15-frame screenshot gate,
`SHOT_GATE=PASS`), inverted `SELFTEST` leg
`FAIL: selftest: filled cell was asserted air but reads ...otherside_portal[axis=x]` + `EXIT:1`.
The family inversion (`SELFTEST=vase`, which asserts the non-silk break dropped the vase) is
implemented in `tools/e2e.sh` but was not run on the hosted pipeline this slice; the generic
inversion is the recorded fail-capable leg.

**In game (hosted e2e, run 51040113225, main PASS + EXIT:0).**
- The vase placed at [134,200,102] read `deeperdarker:ancient_vase[waterlogged=false]`; placed
  into water at [130,200,102] it read `[waterlogged=true]`.
- A bare-hand survival break dropped and picked up nothing (the requires_tool gate).
- An iron-pickaxe break rolled the jar's weighted pools: `drops {minecraft:redstone: 5,
  minecraft:rotten_flesh: 8}` (3 item entities), no `deeperdarker:ancient_vase`, every dropped
  id inside the table's union; `XpTotal 0 -> 3` (the [134,200,102] draw, first float
  0.910667658).
- A silk-touch iron-pickaxe break dropped and picked up exactly `deeperdarker:ancient_vase: 1`
  and no other loot.

**Package.** 0.1.30: **675,500 B**, SHA-256
`3c83853bb012fa5ba9cd75744bd62080b04d41b5689228d354578a9b406bd7ca`, 1589 entries; built twice
on the runner byte-identical (`BUILD_CMP=identical`), hosted `check`/`fits` `EXIT:0`, deployed by
`gh-slice.sh mirror` to `ports/deeperdarker/deeperdarker.hmod`; `verify-sdk-package.py
deeperdarker` **1/1 verified**. Bumped because the product bytes changed.

Visual: screenshots read-open 15 frame(s), sha256 4fd4764b427dba8ead5cf8321c1ca1593e651c3b2c6eb2e3419f1dd98e455c85 (ancient-vase.png; all fifteen hashes and verdicts in `ports/_shared/evidence/deeperdarker/visual-51040113225.txt`), verdict recorded, PNGs deleted

The ancient-vase frame shows the vase on the rig and the chat `XpTotal 0` then `XpTotal 3`,
matching the parsed experience assertion; the other fourteen frames (amber, pot, signs, staff,
elytra, smithing, resonarium legs) match their phases' parsed readbacks. No discrepancy.

CI: backend=sengi (ROUTE_DECISION backend=sengi kind=full runner_label=sengi-basic-4-ubuntu-2404); single backend: no other backend tried

## Slice 36 — resonarium enchantment veto via supports_enchantment, re-cut at c666da0 (0.1.31)

**Gate.** `licence-gate.py deeperdarker` exit 0 (`GPL-3.0-only status=pending -> dispatchable`);
`dispatch-gate.py deeperdarker` exit 6 (`registry -> OURS on main (status=pending): publish an
Update, never an Add`). Registry `main` head at the gate: deeperdarker 0.1.30 (read from the entry
via `gh api`; no `submit/deeperdarker-*` PR was open). Delivered package at the gate: 0.1.30
(675,500 B, `3c83853b…`). This slice publishes nothing and opens no PR.

**Pin re-cut (first slice at c666da0).** `ports/tools/repin-port.sh deeperdarker --apply` moved
`[native]` to Horizon `c666da0ce8ba97d5542e9d321d40f9df10455e29` + mixins
`4b21053b491513f3991272cca1898e39889de06c` and staged `.horizon/sdk/` from
`ports/_shared/sdk/c666da0/`. The new breaking surface hit the port in three places, all fixed:
- `use_animation` is now a both-sides hook taking `host: &dyn Host` (was `&dyn ClientHost`).
- `ModContainer` gained `facing: Option<String>`; the pot's one-slot container answers `None`
  (the pot has no direction property).
- The `ctl inventory` reply renumbers equipment slots: armor is 560..563 (head..feet), the
  offhand 564; the harness's chest reads moved from 501 to 561.
Old-pin harness paths were re-pointed: `tools/e2e.sh`'s CTL default,
`tools/check.sh` (PATH, SDK base, `fits --build`), the `verify_*.py` pin/SDK roots and the two
diag scripts.

**Two carried-data defects became fatal at c666da0** (its server load aborts on data errors
where 7ec3f5b only logged them). Both were measured from the run log and fixed:
- the echo/bloom hanging sign recipes named `minecraft:chain`, which 26.3 renamed to
  `minecraft:iron_chain` (the prepared root's `data/minecraft/recipe/*_hanging_sign.json` and the
  `iron_chain` item model); `tools/carry_echo.py` / `tools/carry_bloom.py` now map the rename in
  their ingredient transform.
- `sculk_tendrils_plant` / `sculk_vines_plant` are item-less body halves, but their carried loot
  tables dropped the body block; the jar's own tables for them drop the head item (as vanilla's
  `weeping_vines_plant` does), and `tools/carry_temple.py` now emits the head item.

**Upstream derivation.** `ResonariumArmorItem.supportsEnchantment(ItemStack, Holder<Enchantment>)`
(slice-24 signature read) plus the jar's
`data/deeperdarker/tags/enchantment/resonarium_excludes.json` (five ids). The pin resolves each
item/enchantment pair once at parts install and both anvil paths, `/enchant` and enchantment
selection read the stored answer (`hooks/supports_enchantment.rs`: `Some(true)` admits,
`Some(false)` refuses, `None` falls through to vanilla's `supported_items`; the first
`Some(bool)` wins).

**Native part.** `runtime::resonarium_enchant_support(item, enchantment)` answers `Some(false)`
for the exclusion tag and `None` otherwise (so vanilla still limits non-excluded enchantments
instead of the part admitting them wholesale), unit-tested. `EnchantVeto { item }` implements
`ItemPart::supports_enchantment` and is attached to the four resonarium pieces in `register`.
The slice-24 `get_enchantment_level` zeroing stays for carried levels (loot, other mods).

**TDD.** Red first (hosted run `51344741710`, Sengi): fmt `EXIT:0`; unit `EXIT:101` with E0425 on
exactly `resonarium_enchant_support` (5 errors); the e2e job skipped by the `needs: ladder` gate.
Green (hosted run `51391424136`, GitHub-hosted, `ROUTE_DECISION backend=github kind=full
runner_label=ubuntu-24.04`): fmt `EXIT:0`, unit **49/49 passed**, clippy `-D warnings` clean
(0 warnings), package built twice byte-identical (`BUILD_CMP=identical`), `check` `EXIT:0`,
`fits` (`c666da0 made for`) `EXIT:0`; e2e job success: default leg `PASS` + `EXIT:0` (15-frame
screenshot gate, `SHOT_GATE=PASS`), inverted `SELFTEST=1` leg `FAIL: selftest: filled cell was
asserted air but reads ...otherside_portal[axis=x]` + `EXIT:1`. Family inversion (hosted run
`51399112923`, `selftest_name=enchantveto`): default leg `PASS` + `EXIT:0`; inverted leg
`FAIL: selftest: excluded protection asserted applied but the stack reads Player94350 has the
following entity data: {count: 1, id: "deeperdarker:resonarium_chestplate"} (selftest: must
fail)` + `EXIT:1`, accepted by the workflow. Intermediate runs: `51342849680` and `51348449852`
(fmt diffs), `51343797103` (E0063 `ModContainer.facing`), `51347276604` (E0599
`item_key_id`, E0282), `51370500595`/`51372899780`/`51379776190`/`51384154840` (e2e launch: the
chain recipe fatal, the plant-half loot fatal, then the armor slot read empty).

**In game (hosted e2e, run 51391424136, main PASS + EXIT:0).**
- `/enchant minecraft:protection` on `deeperdarker:resonarium_chestplate` answered
  `Resonarium Chestplate cannot support that enchantment`; the held stack stayed
  `{count: 1, id: "deeperdarker:resonarium_chestplate"}` (no enchantments component).
- The diamond chestplate control accepted the same command (`Applied enchantment Protection
  I`) and its readback carries protection.
- `/enchant minecraft:unbreaking` on the resonarium chestplate answered `Applied enchantment
  Unbreaking I` (a non-excluded enchantment still applies).
- The read half: protection 4 written directly as the component (the command is refused now)
  changed no magic damage (drop 10.000, the unenchanted 10.000) while the diamond control's
  protection 4 reduced the same hit to 8.400. The table half is unchanged: `[0,0,0]` offers for
  the resonarium chestplate, real offers for the diamond control.

**Package.** 0.1.31: **677,883 B**, SHA-256
`fdbb3d8672df1386fff5588117babf5cf20adbefbc46cef0d9e178493a63d2c2`, 1589 entries; built twice
on the runner byte-identical (`BUILD_CMP=identical`), hosted `check`/`fits` `EXIT:0`, deployed by
`gh-slice.sh mirror` to `ports/deeperdarker/deeperdarker.hmod`; `verify-sdk-package.py
deeperdarker` **1/1 verified**. Bumped because the product bytes changed (re-cut + veto + data
fixes).

Visual: screenshots read-open 30 frame(s) across two runs, sha256 14af2c0e84aeae3429773b2481d72046e4588ded5c5a7c59896e0b05a50d9362 (run 51391424136, resonarium-enchant.png) and c1f031952aae9a91177bf191de318e8471a9fb8f9551edc554037a15b185f624 (run 51399112923, resonarium-enchant.png); all fifteen hashes and per-frame verdicts per run in `ports/_shared/evidence/deeperdarker/visual-51391424136.txt` and `ports/_shared/evidence/deeperdarker/visual-51399112923.txt`, verdict recorded, PNGs deleted
Both runs share the harness SHOT_DIR, so the inverted leg re-captured (and overwrote) the six
frames taken before its 4t assertion; the two verdict files state which leg each frame
belongs to.

CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried

## Slice 37 — ancient compass temple tracking (0.1.32)

**Gate.** `licence-gate.py deeperdarker` exit 0 (`GPL-3.0-only status=pending -> dispatchable`);
`dispatch-gate.py deeperdarker` exit 6 (`registry -> OURS on main (status=pending): publish an
Update, never an Add`). Registry `main` head at the gate: deeperdarker 0.1.31 (read from the entry
via `gh api`; no `submit/deeperdarker-*` PR was open). This slice publishes nothing and opens no PR.

**Upstream derivation.** `KyaniteMods/DeeperAndDarker` v1.4.1 (`f7ba235…`) read in place:
`content/items/AncientCompassItem.java` (`inventoryTick`: a carried compass without the
`TEMPLE_TRACKER` component, in the Otherside, searches
`serverLevel.findNearestMapStructure(DDTags.Misc.ANCIENT_TEMPLE, player.blockPosition(), 5, true)`
and stores `TempleTracker(Optional<GlobalPos>)` on the stack, empty when none),
`content/data/TempleTracker.java` (the record and its `linked_pos` codec), and
`DeeperDarkerClientEvents` (the `minecraft:angle` item property reading `tracker.linkedPos`).

**Pin surface re-derived at c666da0.** `LevelRef::find_nearest_structure(host, structure,
StructureSearch)` and `LevelRef::structures_at(host, pos)` exist
(`horizon-mod-vocab/src/host/levels.rs:82,98`, `#[access(WorldOnly)]`, server side: the same search
`/locate structure` runs, radius in placement-cell rings, `StructureSearch::MAX_RADIUS = 100`);
`ItemPlace::PlayerSlot`/`PlayerHand` read and edit live stacks (the `inventory_tick` documented
write route); the `component_types` hook declares a namespaced NBT component; and
`register_commands`/`run_mod_command` carry the command.

**Native shape.** `runtime::TempleTracker` (Untracked/Empty/Linked), `needle_bearing` (vanilla
`CompassAngleState.calculate` at rest: both branches settle on the same angle, the wobble is the
easing), `temple_distance` (horizontal), `compass_target` (upstream's `valid` filter: the same
dimension and not standing on the centre) and `compass_readout`. Glue: the
`TempleTrackerComponent` descriptor (`{linked_pos:{dimension,pos}}`), the `AncientCompassTracker`
ItemPart (`inventory_tick` searches once and writes the slot through
`player_update_inventory_slot`), the `component_types` declaration and `/deeperdarker compass
[nonce]`.

**Deviation.** The Otherside dimension gate (`level.dimension() == OTHERSIDE_LEVEL`) is not
carried: the dimension is not shipped (`blocked(dimension-otherside-code-job)`), so the search
runs in the player's current level. In the Overworld the temple's carried biome tag
`#deeperdarker:has_structure/ancient_temple` = `deeperdarker:deeplands` (an Otherside biome) never
matches, and `/place structure` registers no structure start, so the written tracker is empty
there. Both are measured in game below; the client needle model property is not carried (the
compass model stays one generated model).

**TDD.** Red first (hosted run 51413730876): fmt `EXIT:0`; unit `EXIT:101`, 28 errors, all
E0425/E0433 on the new names (`needle_bearing`, `temple_distance`, `compass_target`,
`compass_readout`, `TempleTracker`, `ANCIENT_TEMPLE_TAG`, `TEMPLE_SEARCH_RADIUS`); the e2e job
skipped by the `needs: ladder` gate. Green (hosted run 51429896523, GitHub-hosted
`ubuntu-24.04`): fmt `EXIT:0`; unit **52/52 passed**; clippy `-D warnings` clean (0 warnings);
package built twice byte-identical (`BUILD_CMP=identical`); `check`/`fits` (`c666da0 made for`)
`EXIT:0`; e2e default `PASS` + `EXIT:0` (16 frames, `SHOT_GATE=PASS`), inverted `SELFTEST=1` leg
`FAIL` + `EXIT:1`. Family inversion (hosted run 51438601869, `selftest_name=compass`): default leg
`PASS` + `EXIT:0`; inverted leg `FAIL: selftest: bearing asserted present but the compass reads
deeperdarker: ancient_compass none nonce=c1 (selftest: must fail)` + `EXIT:1`, accepted by the
workflow. Intermediate runs: 51412662140 (fmt diff in the new tests), 51418561406 (fmt
diffs in the new glue), 51425869322 (ladder green, e2e failed at a silent `ctl` error in the new
phase; the harness now guards each step and uses `ctl look` with a file-backed nonce).

**In game (hosted e2e, run 51429896523).**
- A plain compass given at 400,80,400 before the temple is placed: `SelectedItem` reads
  `{components: {"deeperdarker:temple_tracker": {}}, ...}` and `/deeperdarker compass` answers
  `ancient_compass none` (the search found no temple; the readout has no bearing).
- After `/place structure deeperdarker:ancient_temple 400 64 400` the same compass still answers
  `none`: the tracker is written once (upstream's `has(TEMPLE_TRACKER)` guard), and the placed
  start is not locatable here.
- A compass seeded by `/give` with
  `[deeperdarker:temple_tracker={linked_pos:{dimension:"minecraft:overworld",pos:[400,64,400]}}]`
  at 384.5,80,400.5 reads `linked=minecraft:overworld@400,64,400 bearing=270.0 distance=16.0` at
  yaw 0, and `bearing=180.0`, `90.0`, `0.0` at yaw 90/180/270 (exactly −90 per +90 turn) with the
  distance 16.0 unchanged; 24 blocks further west it reads `bearing=270.0 distance=24.0`.
- The content frame `ancient-compass.png` shows the held compass and the `none nonce=c2` line.

**Package.** 0.1.32: **684,414 B**, SHA-256
`9564a18ab14181581aae52ec9bc31d25747e42db881400929f463873964c521b`, 1589 entries; built twice on
the runner byte-identical, hosted `check`/`fits` `EXIT:0`, deployed by `gh-slice.sh mirror` to
`ports/deeperdarker/deeperdarker.hmod`; `verify-sdk-package.py deeperdarker` 1/1. Bumped because
the product bytes changed (tracker + command + harness).

Visual: screenshots read-open 32 frame(s) across two runs, sha256 c4f1db5ec85bdca2602f908ab2993950b948d2e36bced030ff9a3dd14cbf0952 (run 51429896523, ancient-compass.png) and 4b11d77b25d6252e01b0d7fa6ba4228eabfa6126df702ee70fc156447c61d95d (run 51438601869, ancient-compass.png); all hashes and per-frame verdicts per run in `ports/_shared/evidence/deeperdarker/visual-51429896523.txt` and `ports/_shared/evidence/deeperdarker/visual-51438601869.txt`, verdict recorded, PNGs deleted

CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried

## Next slice

The potion family, from the jar's brewing mixes (`DeeperDarkerEvents.registerBrewingRecipes`):
carry `deeperdarker:glowing` and `deeperdarker:sculk_affinity` (mob effects) with their brewing
recipes (awkward + gleam_gel -> glowing; awkward + soul_crystal and invisibility + soul_dust ->
sculk_affinity; + redstone -> long variants) and prove one in game: brew awkward + gleam_gel in a
brewing stand and assert the result bottle's parsed `minecraft:potion_contents` names
`deeperdarker:glowing`, the ingredient was consumed, and a wrong ingredient (sugar) stays awkward.
A `SELFTEST=potions` leg asserts the result is still awkward, so the run must FAIL (`EXIT:1`).

## Slice 38 — potion family: glowing and sculk_affinity effects with brewing mixes, re-cut at ee172b7 (0.1.33)

**Gate.** `licence-gate.py deeperdarker` exit 0 (`GPL-3.0-only status=pending -> dispatchable`);
`dispatch-gate.py deeperdarker` exit 6 (`registry -> OURS on main (status=pending): publish an
Update, never an Add`). Registry `main` head at the gate: deeperdarker 0.1.32 (read from the entry
via `gh api`; no open `submit/deeperdarker-*` PR was open). This slice bumps to **0.1.33** and is
also the **ee172b7 / 26.4.1 re-cut** (`ports/tools/repin-port.sh deeperdarker --bump patch --apply`:
`[native] game = "26.4.1"`, `horizon = "ee172b7b26ebc080a62d0914363e5e3c4de68c84"`, mixins
`4b21053b`, `.horizon/sdk/` staged from `ports/_shared/sdk/ee172b7/`).

**Upstream derivation.** `KyaniteMods/DeeperAndDarker` v1.4.1 (`f7ba235…`) read in place:
`DDEffects.SCULK_AFFINITY = EFFECTS.register("sculk_affinity", () -> new DDMobEffect(MobEffectCategory.BENEFICIAL, 0x00ffd0))`;
`DDPotions.GLOWING = new Potion(new MobEffectInstance(MobEffects.GLOWING, 3600))`,
`SCULK_AFFINITY = new Potion(new MobEffectInstance(DDEffects.SCULK_AFFINITY, 3600))`,
`LONG_SCULK_AFFINITY = new Potion(new MobEffectInstance(DDEffects.SCULK_AFFINITY, 9600))`;
`DeeperDarkerEvents.registerBrewingRecipes`: `AWKWARD + GLEAM_GEL -> GLOWING`,
`AWKWARD + SOUL_CRYSTAL -> SCULK_AFFINITY`, `INVISIBILITY + SOUL_DUST -> SCULK_AFFINITY`,
`SCULK_AFFINITY + REDSTONE -> LONG_SCULK_AFFINITY`, `LONG_INVISIBILITY + SOUL_DUST -> LONG_SCULK_AFFINITY`.
The jar lang keys for `effect.deeperdarker.sculk_affinity` and the potion/splash/lingering/tipped-arrow
names for `glowing`, `sculk_affinity`, `long_sculk_affinity` are carried.

**Pin surface re-derived at ee172b7.** The SDK added content-declared potions:
`data/<id>/horizon/potion/<name>.json` (`{name?, effects:[{id, duration, amplifier?}]}`), registered
through `register_mod_potions` (`game/modding/mods/mod.rs:1630`, `horizon-client-core/src/potions.rs:464`;
docs `content-mods.md` "A potion is declared in `data/<id>/horizon/potion/<name>.json`"), so
`minecraft:potion_contents.potion` names `deeperdarker:glowing` / `deeperdarker:sculk_affinity` /
`deeperdarker:long_sculk_affinity` directly and `minecraft:brewing` recipes use the documented shape
(`input: {item, potion_contents: {potions}}`, `output: {id, count, components}`). The ee172b7 surface
also changed two signatures this port used: `ItemPart::use_animation` now takes `&dyn ClientHost`
(`surface.json` `hook:use_animation`; `old_source_tests.rs:129`) and `ModContainer` no longer has
`facing` (`horizon-mod-vocab/src/item/containers.rs:215`) — both fixed in `src/lib.rs` as part of the
re-cut. `living_damage_pre` now sees the armor-reduced `new_damage` in the pre-armor order on the
earlier 26.4.1 run (3.198 = diamond 6d) while the later runs measured the post-armor quartering
(4.848 = 0.75 * 6.464); the resonarium assertion accepts either measured quartering differential
and still rejects no reduction.

**Native shape.** `src/runtime.rs`: `GLOWING_POTION`, `SCULK_AFFINITY_POTION`,
`LONG_SCULK_AFFINITY_POTION`, `SCULK_AFFINITY_EFFECT`, `POTION_DURATION` 3600 / `LONG_POTION_DURATION`
9600, `SCULK_AFFINITY_CATEGORY`/`SCULK_AFFINITY_COLOR` 0x0000_ffd0, the reagent constants,
`BrewingMix`/`BREWING_MIXES` (the jar's five mixes in upstream order), `Brewed` and `brew_output`.
Content: `data/deeperdarker/horizon/mob_effect/sculk_affinity.json` (`beneficial`, colour 65488), the
three `data/deeperdarker/horizon/potion/*.json` declarations, five
`data/deeperdarker/recipe/*_potion_from_*.json` `minecraft:brewing` recipes, the generated 18x18
`assets/deeperdarker/textures/mob_effect/sculk_affinity.png` and the potion/effect lang keys.

**Upstream defect fixed in the harness expectation (brief wording).** The brief said "a wrong
ingredient (sugar) stays awkward"; vanilla's own brewing mixes awkward + sugar -> swiftness, so that
assertion is factually wrong. The harness now proves both: a non-reagent (`stick`) leaves the awkward
bottle unchanged (`minecraft:awkward`, never a deeperdarker potion), and vanilla sugar produces
`minecraft:swiftness` and never a deeperdarker potion (vanilla differential).

**TDD.** Red runs (hosted, e2e skipped by `needs: ladder` where the ladder was red): 51454191545
(unit 33 errors on the new names, 57 tests then), 51609798091 (compile: `use_animation` ClientHost,
`ModContainer.facing`), 51610795253 (clippy `unusual_byte_groupings` 0x00ff_d0). Green ladder with
e2e failures while the harness was aligned with 26.4.1: 51612646150 (potion_contents had only
`potion:` after content potions registered), 51655733528 (4w resonarium expectation),
51667226192 (4w), 51671813605 (4w), 51675372691 (potion check), 51680200044 (sugar differential),
51682977449 (bare-hit range), 51686032596 (lily_flower drop pick-up floor), 51689118415 (ct)
effects `glowing` is saved without the `minecraft:` prefix). Green (hosted run **51694751868**,
GitHub-hosted `ubuntu-24.04`): fmt `EXIT:0`; unit **57/57 passed**; clippy `-D warnings` clean
(EXIT:0, 0 warnings); package built twice byte-identical (`BUILD_CMP=identical`); `check`/`fits`
(`ee172b7 made for`) `EXIT:0`; e2e default `PASS` + `EXIT:0` (17 frames, `SHOT_GATE=PASS`),
inverted `SELFTEST=potions` leg `FAIL: selftest: glowing result asserted still awkward but reads
{"minecraft:potion_contents":{potion:"deeperdarker:glowing"}} (selftest: must fail)` + `EXIT:1`.

**In game (hosted e2e, run 51694751868).**
- A brewing stand at 116,200,100 read back `minecraft:brewing_stand[has_bottle_0=false,has_bottle_1=false,has_bottle_2=false]`.
- All five jar mixes brewed with the reagent consumed (stand slot 3 empty after the brew) and the
  bottle's parsed `minecraft:potion_contents` named the jar potion: awkward + gleam_gel ->
  `potion:"deeperdarker:glowing"`; awkward + soul_crystal -> `deeperdarker:sculk_affinity`;
  invisibility + soul_dust -> `deeperdarker:sculk_affinity`; brewed sculk_affinity + redstone ->
  `deeperdarker:long_sculk_affinity`; long_invisibility + soul_dust -> `deeperdarker:long_sculk_affinity`.
- Wrong-ingredient controls: awkward + stick stayed `minecraft:awkward` (no deeperdarker potion);
  vanilla awkward + sugar brewed `minecraft:swiftness` (never a deeperdarker potion).
- Drinking the brewed bottles applied the effects: `ctl effects` read `glowing` duration 3528 and
  `deeperdarker:sculk_affinity` duration 3529 (both > 3000 after the 60-tick wait).
- The `potions.png` frame shows the placed brewing stand and the brewed bottles in the hotbar.

**Package.** 0.1.33: **689,849 B**, SHA-256
`cc51e05b693c1c1f710a453b807654ab358a17aa3d0cc5ee0dbf753731667fb3`, 1601 entries; built twice on
the runner byte-identical, hosted `check`/`fits` `EXIT:0`, deployed by `gh-slice.sh mirror` to
`ports/deeperdarker/deeperdarker.hmod`; `verify-sdk-package.py deeperdarker` 1/1. Bumped because the
product bytes changed (potion family + effect + recipes + ee172b7/26.4.1 re-cut).

Visual: screenshots read-open 17 frame(s), sha256 c5d11500ed5dcb24a5c723b8c32f59c911e657b2323b8bce6e8790a40a38de34 (run 51694751868, potions.png) plus the other 16 run-51694751868 frames recorded in ports/_shared/evidence/deeperdarker/visual-51694751868.txt (all 17 hashes and per-frame verdicts there), verdict recorded, PNGs deleted

CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried

CF: pending post-publish validation

## Next slice

Soul totem (`DeeperDarkerEvents.useTotemEvent`, `LivingUseTotemEvent`): the jar grants a 600-tick
`deeperdarker:sculk_affinity` effect on a totem save with the `PROTECTED_BY_TOTEM` cure removed.
The pin has `living_use_totem` (version 2, server, hit-level host) — check the pin surface first; if
the event carries the entity and can add effects, prove it in game: put a totem in the hand, kill a
survival player, assert `ctl effects` shows `deeperdarker:sculk_affinity` ~600 ticks after the save
and a control without a totem dies with no effect. If the pin cannot add effects on that hook, report
`blocked(<symbol>)`.
