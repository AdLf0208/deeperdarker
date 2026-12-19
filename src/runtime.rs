//! Pure rules for Deeper and Darker's Otherside portal formation.
//!
//! Upstream behaviour (observed from the jar's data and the Heart of the
//! Deep item): using a Heart of the Deep on a block attempts to spawn an
//! `otherside_portal` filling in a rectangular frame of
//! `minecraft:reinforced_deepslate`. The interior must be empty air,
//! 2..=21 wide and 2..=21 high, in either a vertical X plane (width along
//! X) or a vertical Z plane (width along Z). The heart is consumed only
//! when a portal actually forms.

/// A single world cell as the frame detector sees it.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Cell {
    /// `minecraft:reinforced_deepslate` — the only frame material.
    Frame,
    /// Air (or a cell already holding portal, which counts as empty for
    /// measuring but blocks a fresh spawn).
    Empty,
    /// Anything else.
    Other,
}

/// The plane the portal fills: width runs along X, or along Z.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Axis {
    X,
    Z,
}

impl Axis {
    /// The `axis` property value the placed portal blocks carry.
    #[must_use]
    pub const fn property(self) -> &'static str {
        match self {
            Axis::X => "x",
            Axis::Z => "z",
        }
    }
}

/// A detected, complete portal frame ready to fill.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct PortalGeom {
    /// Which plane the portal fills.
    pub axis: Axis,
    /// The interior cell with the smallest width/height coordinates.
    pub bottom_left: [i32; 3],
    /// Interior width in cells (2..=21).
    pub width: u32,
    /// Interior height in cells (2..=21).
    pub height: u32,
}

impl PortalGeom {
    /// Every interior cell the portal blocks must occupy.
    #[must_use]
    pub fn cells(&self) -> Vec<[i32; 3]> {
        let mut out = Vec::with_capacity((self.width * self.height) as usize);
        for h in 0..self.height {
            for w in 0..self.width {
                let [x, y, z] = self.bottom_left;
                out.push(match self.axis {
                    Axis::X => [x + w as i32, y + h as i32, z],
                    Axis::Z => [x, y + h as i32, z + w as i32],
                });
            }
        }
        out
    }
}

/// Minimum interior width/height of a portal frame.
pub const MIN_SIZE: u32 = 2;
/// Maximum interior width/height of a portal frame.
pub const MAX_SIZE: u32 = 21;

/// Find a complete portal frame enclosing the empty cell `at`, trying the
/// X plane first (upstream's order). `get` classifies world cells.
#[must_use]
pub fn find_portal<F: Fn([i32; 3]) -> Cell>(at: [i32; 3], get: &F) -> Option<PortalGeom> {
    find_in_plane(at, get, Axis::X).or_else(|| find_in_plane(at, get, Axis::Z))
}

/// Whether `id` is the Heart of the Deep item that forms portals.
#[must_use]
pub fn is_heart(id: &str) -> bool {
    id == "deeperdarker:heart_of_the_deep"
}

/// The frame block id the detector looks for, in glue terms.
pub const FRAME_BLOCK: &str = "minecraft:reinforced_deepslate";
/// The portal block id placed on success.
pub const PORTAL_BLOCK: &str = "deeperdarker:otherside_portal";

fn find_in_plane<F: Fn([i32; 3]) -> Cell>(at: [i32; 3], get: &F, axis: Axis) -> Option<PortalGeom> {
    if get(at) != Cell::Empty {
        return None;
    }
    // Width axis offset for a cell: (along-width, fixed).
    let step = |p: [i32; 3], dw: i32, dy: i32| -> [i32; 3] {
        match axis {
            Axis::X => [p[0] + dw, p[1] + dy, p[2]],
            Axis::Z => [p[0], p[1] + dy, p[2] + dw],
        }
    };
    // Down to the bottom interior row: empty above a frame row.
    let mut bottom = at;
    let mut guard = 0;
    while get(step(bottom, 0, -1)) == Cell::Empty {
        bottom = step(bottom, 0, -1);
        guard += 1;
        if guard > MAX_SIZE as i32 + 1 {
            return None;
        }
    }
    if get(step(bottom, 0, -1)) != Cell::Frame {
        return None;
    }
    // Width: extend both ways while empty with frame below.
    let mut left = bottom;
    let mut width_from_left = 1u32;
    while get(step(left, -1, 0)) == Cell::Empty && get(step(left, -1, -1)) == Cell::Frame {
        left = step(left, -1, 0);
        width_from_left += 1;
        if width_from_left > MAX_SIZE {
            return None;
        }
    }
    if get(step(left, -1, 0)) != Cell::Frame || get(step(left, -1, -1)) != Cell::Frame {
        return None;
    }
    let mut width = width_from_left;
    let mut cursor = bottom;
    loop {
        let next = step(cursor, 1, 0);
        if get(next) == Cell::Empty && get(step(next, 0, -1)) == Cell::Frame {
            width += 1;
            if width > MAX_SIZE {
                return None;
            }
            cursor = next;
        } else {
            break;
        }
    }
    let right = step(left, width as i32 - 1, 0);
    if get(step(right, 1, 0)) != Cell::Frame || get(step(right, 1, -1)) != Cell::Frame {
        return None;
    }
    // Height: side columns frame, interior empty, top frame row.
    let mut height = 0u32;
    loop {
        let row_left = step(left, 0, height as i32);
        if get(step(row_left, -1, 0)) != Cell::Frame
            || get(step(row_left, width as i32, 0)) != Cell::Frame
        {
            break;
        }
        let mut all_empty = true;
        for w in 0..width {
            if get(step(left, w as i32, height as i32)) != Cell::Empty {
                all_empty = false;
                break;
            }
        }
        if !all_empty {
            break;
        }
        height += 1;
        if height > MAX_SIZE {
            return None;
        }
    }
    if !(MIN_SIZE..=MAX_SIZE).contains(&height) || !(MIN_SIZE..=MAX_SIZE).contains(&width) {
        return None;
    }
    // Top frame row across the whole width.
    for w in 0..width {
        if get(step(left, w as i32, height as i32)) != Cell::Frame {
            return None;
        }
    }
    Some(PortalGeom {
        axis,
        bottom_left: left,
        width,
        height,
    })
}

/// Ancient temple templates in the jar (`data/deeperdarker/structure/
/// ancient_temple/`, including the two 1x4x1 mob-spawner templates).
pub const TEMPLE_TEMPLATE_COUNT: usize = 46;
/// Template pool files under `worldgen/template_pool/ancient_temple/`.
pub const TEMPLE_POOL_FILE_COUNT: usize = 9;
/// Weighted pool elements across those nine files.
pub const TEMPLE_POOL_ELEMENT_COUNT: usize = 46;

/// Signature block for the placed-temple assertion: it occurs only in
/// the four start-pool templates, so a successful `/place structure`
/// must show it.
pub const TEMPLE_SIGNATURE_BLOCK: &str = "deeperdarker:sculk_gleam";
/// `sculk_gleam` cells in each start template (`center_0..3`).
pub const TEMPLE_START_GLEAM_COUNTS: [u32; 4] = [8, 8, 8, 5];
/// Minimum `TEMPLE_SIGNATURE_BLOCK` cells any start template places.
pub const TEMPLE_SIGNATURE_MIN: u32 = 5;

/// Every `deeperdarker:` block id the carried temple route references:
/// the 20 ids in the template palettes plus the three ore outputs only
/// the degradation processor writes (iron, copper, gold). Each is
/// registered as content so templates place real blocks instead of the
/// pin's unknown-block-to-air fallback, and so the processor list
/// decodes (an unknown block fails the whole list).
pub const TEMPLE_BLOCK_IDS: &[&str] = &[
    "deeperdarker:ancient_vase",
    "deeperdarker:chiseled_sculk_stone",
    "deeperdarker:crystallized_amber",
    "deeperdarker:cut_sculk_stone",
    "deeperdarker:cut_sculk_stone_wall",
    "deeperdarker:sculk_gleam",
    "deeperdarker:sculk_stone",
    "deeperdarker:sculk_stone_bricks",
    "deeperdarker:sculk_stone_copper_ore",
    "deeperdarker:sculk_stone_diamond_ore",
    "deeperdarker:sculk_stone_gold_ore",
    "deeperdarker:sculk_stone_iron_ore",
    "deeperdarker:sculk_stone_tile_slab",
    "deeperdarker:sculk_stone_tile_stairs",
    "deeperdarker:sculk_stone_tiles",
    "deeperdarker:sculk_tendrils",
    "deeperdarker:sculk_tendrils_plant",
    "deeperdarker:sculk_vines",
    "deeperdarker:sculk_vines_plant",
    "deeperdarker:smooth_sculk_stone",
    "deeperdarker:smooth_sculk_stone_slab",
    "deeperdarker:smooth_sculk_stone_stairs",
    "deeperdarker:smooth_sculk_stone_wall",
];

/// One rule of the jar's `ancient_temple_degradation` processor list,
/// reduced to the block-level facts the carried list must preserve:
/// input block, draw probability, output block. State-specific inputs
/// (stairs facing/half/shape) share an input block here; the carried
/// JSON keeps the jar's per-state rules.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct DegradationRule {
    pub input_block: &'static str,
    pub probability: f32,
    pub output_block: &'static str,
}

/// The 29 rules of `ancient_temple_degradation.json`, in jar order:
/// `deepslate_bricks` cracks/polishes/cobbles, brick stairs polish or
/// cobble per state, tiles crack, cobbled turns to smooth basalt,
/// vases vanish, sensors/shriekers become veins, raw blocks become
/// sculk ores and a diamond ore wears back to plain sculk stone.
pub const DEGRADATION_RULES: &[DegradationRule] = &[
    DegradationRule {
        input_block: "minecraft:deepslate_bricks",
        probability: 0.12,
        output_block: "minecraft:cracked_deepslate_bricks",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_bricks",
        probability: 0.09,
        output_block: "minecraft:polished_deepslate",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_bricks",
        probability: 0.07,
        output_block: "minecraft:cobbled_deepslate",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.09,
        output_block: "minecraft:polished_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.09,
        output_block: "minecraft:polished_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.09,
        output_block: "minecraft:polished_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.09,
        output_block: "minecraft:polished_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.09,
        output_block: "minecraft:polished_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.09,
        output_block: "minecraft:polished_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.09,
        output_block: "minecraft:polished_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.09,
        output_block: "minecraft:polished_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.07,
        output_block: "minecraft:cobbled_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.07,
        output_block: "minecraft:cobbled_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.07,
        output_block: "minecraft:cobbled_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.07,
        output_block: "minecraft:cobbled_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.07,
        output_block: "minecraft:cobbled_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.07,
        output_block: "minecraft:cobbled_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.07,
        output_block: "minecraft:cobbled_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_brick_stairs",
        probability: 0.07,
        output_block: "minecraft:cobbled_deepslate_stairs",
    },
    DegradationRule {
        input_block: "minecraft:deepslate_tiles",
        probability: 0.25,
        output_block: "minecraft:cracked_deepslate_tiles",
    },
    DegradationRule {
        input_block: "minecraft:cobbled_deepslate",
        probability: 0.05,
        output_block: "minecraft:smooth_basalt",
    },
    DegradationRule {
        input_block: "deeperdarker:ancient_vase",
        probability: 0.25,
        output_block: "minecraft:air",
    },
    DegradationRule {
        input_block: "minecraft:sculk_sensor",
        probability: 0.1,
        output_block: "minecraft:sculk_vein",
    },
    DegradationRule {
        input_block: "minecraft:sculk_shrieker",
        probability: 0.09,
        output_block: "minecraft:sculk_vein",
    },
    DegradationRule {
        input_block: "minecraft:raw_iron_block",
        probability: 0.16,
        output_block: "deeperdarker:sculk_stone_iron_ore",
    },
    DegradationRule {
        input_block: "minecraft:raw_copper_block",
        probability: 0.16,
        output_block: "deeperdarker:sculk_stone_copper_ore",
    },
    DegradationRule {
        input_block: "minecraft:raw_gold_block",
        probability: 0.16,
        output_block: "deeperdarker:sculk_stone_gold_ore",
    },
    DegradationRule {
        input_block: "deeperdarker:sculk_stone_diamond_ore",
        probability: 0.7,
        output_block: "deeperdarker:sculk_stone",
    },
    DegradationRule {
        input_block: "minecraft:diamond_block",
        probability: 0.5,
        output_block: "deeperdarker:sculk_stone_diamond_ore",
    },
];

/// The five ancient_temple chest loot tables carried this slice, by
/// their in-game ids (the temple templates' chest block entities name
/// `deeperdarker:chests/ancient_temple_*`).
pub const LOOT_TABLE_IDS: &[&str] = &[
    "deeperdarker:chests/ancient_temple_apex",
    "deeperdarker:chests/ancient_temple_basement",
    "deeperdarker:chests/ancient_temple_fountain",
    "deeperdarker:chests/ancient_temple_secret",
    "deeperdarker:chests/ancient_temple_storage",
];

/// Every `deeperdarker:` item id the five tables roll (jar census,
/// slice 3): two already declared in slices 1-2 (`sculk_stone`,
/// `crystallized_amber`), one new block (`echo_log`, declared this
/// slice), and the nine new plain items in [`LOOT_NEW_ITEM_IDS`].
pub const LOOT_DEEPERDARKER_UNION: &[&str] = &[
    "deeperdarker:crystallized_amber",
    "deeperdarker:echo_log",
    "deeperdarker:grime_ball",
    "deeperdarker:grime_brick",
    "deeperdarker:resonarium_upgrade_smithing_template",
    "deeperdarker:sculk_bone",
    "deeperdarker:sculk_stone",
    "deeperdarker:sculk_transmitter",
    "deeperdarker:soul_crystal",
    "deeperdarker:soul_dust",
    "deeperdarker:warden_carapace",
    "deeperdarker:warden_upgrade_smithing_template",
];

/// Plain items declared this slice because the temple tables roll them
/// (generated art, stick template; no behaviour yet).
pub const LOOT_NEW_ITEM_IDS: &[&str] = &[
    "deeperdarker:grime_ball",
    "deeperdarker:grime_brick",
    "deeperdarker:resonarium_upgrade_smithing_template",
    "deeperdarker:sculk_bone",
    "deeperdarker:sculk_transmitter",
    "deeperdarker:soul_crystal",
    "deeperdarker:soul_dust",
    "deeperdarker:warden_carapace",
    "deeperdarker:warden_upgrade_smithing_template",
];

/// New block declared this slice because the storage table rolls it
/// (oak_log template, with its block item and a self-drop loot table).
pub const LOOT_NEW_BLOCK_IDS: &[&str] = &["deeperdarker:echo_log"];

/// Vanilla (`minecraft:`) ids in the rolled union, jar census. These
/// need no declaration here; the census test pins the count so a table
/// edit that adds a new deeperdarker id (or drops one) is caught.
pub const LOOT_VANILLA_UNION_COUNT: usize = 40;

/// The one table entry not carried: the basement table's weight-1
/// `minecraft:book` whose `enchant_randomly` options name
/// `deeperdarker:catalysis`, an enchantment whose effect type
/// (`deeperdarker:catalyze_environment`) is Java code the pin cannot
/// express. Recorded `blocked(deeperdarker:catalysis)` for that entry
/// only; the entry is omitted from the carried table.
pub const LOOT_BLOCKED_ENTRIES: &[&str] = &["deeperdarker:catalysis"];

/// New blocks declared this slice (the echo wood set around the
/// slice-3 `echo_log`): 20 blockstates measured from the jar,
/// including the two wall-sign forms and the potted sapling, which
/// carry no item of their own (`"item": false` declarations).
pub const ECHO_NEW_BLOCK_IDS: &[&str] = &[
    "deeperdarker:echo_wood",
    "deeperdarker:stripped_echo_log",
    "deeperdarker:stripped_echo_wood",
    "deeperdarker:echo_planks",
    "deeperdarker:echo_stairs",
    "deeperdarker:echo_slab",
    "deeperdarker:echo_fence",
    "deeperdarker:echo_fence_gate",
    "deeperdarker:echo_door",
    "deeperdarker:echo_trapdoor",
    "deeperdarker:echo_button",
    "deeperdarker:echo_pressure_plate",
    "deeperdarker:echo_sign",
    "deeperdarker:echo_wall_sign",
    "deeperdarker:echo_hanging_sign",
    "deeperdarker:echo_wall_hanging_sign",
    "deeperdarker:echo_leaves",
    "deeperdarker:echo_sapling",
    "deeperdarker:potted_echo_sapling",
    "deeperdarker:echo_soil",
];

/// The 13 echo-wood recipes carried from the jar (12 shaped/shapeless
/// set recipes plus the shapeless planks recipe), by output id.
pub const ECHO_WOOD_RECIPE_IDS: &[&str] = &[
    "deeperdarker:echo_planks",
    "deeperdarker:echo_wood",
    "deeperdarker:stripped_echo_wood",
    "deeperdarker:echo_stairs",
    "deeperdarker:echo_slab",
    "deeperdarker:echo_fence",
    "deeperdarker:echo_fence_gate",
    "deeperdarker:echo_door",
    "deeperdarker:echo_trapdoor",
    "deeperdarker:echo_button",
    "deeperdarker:echo_pressure_plate",
    "deeperdarker:echo_sign",
    "deeperdarker:echo_hanging_sign",
];

/// The jar's `deeperdarker:echo_logs` tag (block and item forms):
/// the four log/wood blocks the planks recipe accepts.
pub const ECHO_LOGS_TAG_IDS: &[&str] = &[
    "deeperdarker:echo_log",
    "deeperdarker:echo_wood",
    "deeperdarker:stripped_echo_log",
    "deeperdarker:stripped_echo_wood",
];

/// Echo boat items: entity items, not blocks. Their placement needs
/// boat entity registration the pin does not offer, so both stay
/// `blocked(no-entity-type-registration)` and are not declared.
pub const ECHO_BOAT_ITEM_IDS: &[&str] = &["deeperdarker:echo_boat", "deeperdarker:echo_chest_boat"];

/// New blocks declared this slice (the bloom wood set): 18 blockstates
/// measured from the jar — the `blooming_stem` log analogue (a
/// six-direction pipe block; the mushroom_stem template carries
/// exactly those properties) and its stripped form, `bloom_planks`
/// with its shaped family, the moss and blooming sculk blocks, and
/// the potted stem. The two wall-sign forms carry no item.
pub const BLOOM_NEW_BLOCK_IDS: &[&str] = &[
    "deeperdarker:blooming_stem",
    "deeperdarker:stripped_blooming_stem",
    "deeperdarker:bloom_planks",
    "deeperdarker:bloom_stairs",
    "deeperdarker:bloom_slab",
    "deeperdarker:bloom_fence",
    "deeperdarker:bloom_fence_gate",
    "deeperdarker:bloom_door",
    "deeperdarker:bloom_trapdoor",
    "deeperdarker:bloom_button",
    "deeperdarker:bloom_pressure_plate",
    "deeperdarker:bloom_sign",
    "deeperdarker:bloom_wall_sign",
    "deeperdarker:bloom_hanging_sign",
    "deeperdarker:bloom_wall_hanging_sign",
    "deeperdarker:blooming_moss_block",
    "deeperdarker:blooming_sculk_stone",
    "deeperdarker:potted_blooming_stem",
];

/// The 11 bloom recipes carried from the jar (the shapeless planks
/// recipe plus the planks family), by output id. The jar's
/// `bloom_boat` / `bloom_chest_boat` recipes are not carried (no boat
/// block/entity yet).
pub const BLOOM_WOOD_RECIPE_IDS: &[&str] = &[
    "deeperdarker:bloom_planks",
    "deeperdarker:bloom_stairs",
    "deeperdarker:bloom_slab",
    "deeperdarker:bloom_fence",
    "deeperdarker:bloom_fence_gate",
    "deeperdarker:bloom_door",
    "deeperdarker:bloom_trapdoor",
    "deeperdarker:bloom_button",
    "deeperdarker:bloom_pressure_plate",
    "deeperdarker:bloom_sign",
    "deeperdarker:bloom_hanging_sign",
];

/// The jar's `deeperdarker:bloom_stems` tag (block and item forms):
/// the two stem blocks the planks recipe accepts.
pub const BLOOM_STEMS_TAG_IDS: &[&str] = &[
    "deeperdarker:blooming_stem",
    "deeperdarker:stripped_blooming_stem",
];

/// Bloom boat items: entity items, not blocks, blocked on boat entity
/// registration like the echo boats.
pub const BLOOM_BOAT_ITEM_IDS: &[&str] =
    &["deeperdarker:bloom_boat", "deeperdarker:bloom_chest_boat"];

/// New blocks declared this slice (the gloomslate dressed-stone
/// family): 26 blockstates measured from the jar — the
/// gloomslate/cobbled/polished/brick variant forms plus the
/// cut/smooth/tiles/chiseled bases and their stairs/slab/wall
/// variants. The four undecorated bases (gloomslate,
/// cobbled_gloomslate, polished_gloomslate, gloomslate_bricks) were
/// declared in slice 1.
pub const DRESSED_NEW_BLOCK_IDS: &[&str] = &[
    "deeperdarker:gloomslate_slab",
    "deeperdarker:gloomslate_stairs",
    "deeperdarker:gloomslate_wall",
    "deeperdarker:cobbled_gloomslate_slab",
    "deeperdarker:cobbled_gloomslate_stairs",
    "deeperdarker:cobbled_gloomslate_wall",
    "deeperdarker:polished_gloomslate_slab",
    "deeperdarker:polished_gloomslate_stairs",
    "deeperdarker:polished_gloomslate_wall",
    "deeperdarker:gloomslate_brick_slab",
    "deeperdarker:gloomslate_brick_stairs",
    "deeperdarker:gloomslate_brick_wall",
    "deeperdarker:gloomslate_brick_fence",
    "deeperdarker:cut_gloomslate",
    "deeperdarker:cut_gloomslate_slab",
    "deeperdarker:cut_gloomslate_stairs",
    "deeperdarker:cut_gloomslate_wall",
    "deeperdarker:smooth_gloomslate",
    "deeperdarker:smooth_gloomslate_slab",
    "deeperdarker:smooth_gloomslate_stairs",
    "deeperdarker:smooth_gloomslate_wall",
    "deeperdarker:gloomslate_tiles",
    "deeperdarker:gloomslate_tile_slab",
    "deeperdarker:gloomslate_tile_stairs",
    "deeperdarker:gloomslate_tile_wall",
    "deeperdarker:chiseled_gloomslate",
];

/// The 25 shaped dressed-stone recipes carried from the jar, by
/// output id (the file name is the output id for each).
pub const DRESSED_SHAPED_RECIPE_IDS: &[&str] = &[
    "deeperdarker:chiseled_gloomslate",
    "deeperdarker:cobbled_gloomslate_slab",
    "deeperdarker:cobbled_gloomslate_stairs",
    "deeperdarker:cobbled_gloomslate_wall",
    "deeperdarker:cut_gloomslate",
    "deeperdarker:cut_gloomslate_slab",
    "deeperdarker:cut_gloomslate_stairs",
    "deeperdarker:cut_gloomslate_wall",
    "deeperdarker:gloomslate_brick_fence",
    "deeperdarker:gloomslate_brick_slab",
    "deeperdarker:gloomslate_brick_stairs",
    "deeperdarker:gloomslate_brick_wall",
    "deeperdarker:gloomslate_slab",
    "deeperdarker:gloomslate_stairs",
    "deeperdarker:gloomslate_tile_slab",
    "deeperdarker:gloomslate_tile_stairs",
    "deeperdarker:gloomslate_tile_wall",
    "deeperdarker:gloomslate_tiles",
    "deeperdarker:gloomslate_wall",
    "deeperdarker:polished_gloomslate_slab",
    "deeperdarker:polished_gloomslate_stairs",
    "deeperdarker:polished_gloomslate_wall",
    "deeperdarker:smooth_gloomslate_slab",
    "deeperdarker:smooth_gloomslate_stairs",
    "deeperdarker:smooth_gloomslate_wall",
];

/// The 46 stonecutting recipes carried from the jar (43 outputting
/// new dressed blocks, 3 completing the polished/bricks bases), by
/// recipe id. The pin loader registers `minecraft:stonecutting`
/// with a plain-string ingredient (prepared 26.3 vanilla shape).
pub const DRESSED_STONECUTTING_RECIPE_IDS: &[&str] = &[
    "deeperdarker:chiseled_gloomslate_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:chiseled_gloomslate_from_gloomslate_bricks_stonecutting",
    "deeperdarker:cobbled_gloomslate_slab_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:cobbled_gloomslate_stairs_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:cobbled_gloomslate_wall_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:cut_gloomslate_slab_from_cut_gloomslate_stonecutting",
    "deeperdarker:cut_gloomslate_slab_from_smooth_gloomslate_stonecutting",
    "deeperdarker:cut_gloomslate_stairs_from_cut_gloomslate_stonecutting",
    "deeperdarker:cut_gloomslate_stairs_from_smooth_gloomslate_stonecutting",
    "deeperdarker:cut_gloomslate_wall_from_cut_gloomslate_stonecutting",
    "deeperdarker:cut_gloomslate_wall_from_smooth_gloomslate_stonecutting",
    "deeperdarker:gloomslate_brick_slab_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:gloomslate_brick_slab_from_gloomslate_bricks_stonecutting",
    "deeperdarker:gloomslate_brick_slab_from_polished_gloomslate_stonecutting",
    "deeperdarker:gloomslate_brick_stairs_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:gloomslate_brick_stairs_from_gloomslate_bricks_stonecutting",
    "deeperdarker:gloomslate_brick_stairs_from_polished_gloomslate_stonecutting",
    "deeperdarker:gloomslate_brick_wall_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:gloomslate_brick_wall_from_gloomslate_bricks_stonecutting",
    "deeperdarker:gloomslate_brick_wall_from_polished_gloomslate_stonecutting",
    "deeperdarker:gloomslate_bricks_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:gloomslate_bricks_from_polished_gloomslate_stonecutting",
    "deeperdarker:gloomslate_slab_from_gloomslate_stonecutting",
    "deeperdarker:gloomslate_stairs_from_gloomslate_stonecutting",
    "deeperdarker:gloomslate_tile_slab_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:gloomslate_tile_slab_from_gloomslate_tiles_stonecutting",
    "deeperdarker:gloomslate_tile_slab_from_polished_gloomslate_stonecutting",
    "deeperdarker:gloomslate_tile_stairs_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:gloomslate_tile_stairs_from_gloomslate_tiles_stonecutting",
    "deeperdarker:gloomslate_tile_stairs_from_polished_gloomslate_stonecutting",
    "deeperdarker:gloomslate_tile_wall_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:gloomslate_tile_wall_from_gloomslate_tiles_stonecutting",
    "deeperdarker:gloomslate_tile_wall_from_polished_gloomslate_stonecutting",
    "deeperdarker:gloomslate_tiles_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:gloomslate_tiles_from_polished_gloomslate_stonecutting",
    "deeperdarker:gloomslate_wall_from_gloomslate_stonecutting",
    "deeperdarker:polished_gloomslate_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:polished_gloomslate_slab_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:polished_gloomslate_slab_from_polished_gloomslate_stonecutting",
    "deeperdarker:polished_gloomslate_stairs_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:polished_gloomslate_stairs_from_polished_gloomslate_stonecutting",
    "deeperdarker:polished_gloomslate_wall_from_cobbled_gloomslate_stonecutting",
    "deeperdarker:polished_gloomslate_wall_from_polished_gloomslate_stonecutting",
    "deeperdarker:smooth_gloomslate_slab_from_smooth_gloomslate_stonecutting",
    "deeperdarker:smooth_gloomslate_stairs_from_smooth_gloomslate_stonecutting",
    "deeperdarker:smooth_gloomslate_wall_from_smooth_gloomslate_stonecutting",
];

/// The 2 smelting recipes carried from the jar: gloomslate from
/// cobbled (the base leg) and smooth_gloomslate from gloomslate.
pub const DRESSED_SMELTING_RECIPE_IDS: &[&str] =
    &["deeperdarker:gloomslate", "deeperdarker:smooth_gloomslate"];

/// New blocks declared this slice (the gloomslate ore line): 11
/// blockstates measured from the jar — the 8 `gloomslate_*_ore`
/// blocks, `enriched_gloomslate_bricks`, `gloomslate_light` and
/// `gloomslate_pot`. The 30 other gloomslate-family blocks were
/// declared in slices 1 and 6.
pub const ORELINE_NEW_BLOCK_IDS: &[&str] = &[
    "deeperdarker:gloomslate_coal_ore",
    "deeperdarker:gloomslate_copper_ore",
    "deeperdarker:gloomslate_gold_ore",
    "deeperdarker:gloomslate_iron_ore",
    "deeperdarker:gloomslate_lapis_ore",
    "deeperdarker:gloomslate_redstone_ore",
    "deeperdarker:gloomslate_diamond_ore",
    "deeperdarker:gloomslate_emerald_ore",
    "deeperdarker:enriched_gloomslate_bricks",
    "deeperdarker:gloomslate_light",
    "deeperdarker:gloomslate_pot",
];

/// The 8 smelting ore recipes carried from the jar (200 ticks each),
/// by recipe id: one gloomslate ore to its parsed vanilla drop
/// (coal, copper ingot, diamond, emerald, gold ingot, iron ingot,
/// lapis lazuli, redstone).
pub const ORELINE_SMELTING_RECIPE_IDS: &[&str] = &[
    "deeperdarker:coal_from_smelting_gloomslate_coal_ore",
    "deeperdarker:copper_ingot_from_smelting_gloomslate_copper_ore",
    "deeperdarker:diamond_from_smelting_gloomslate_diamond_ore",
    "deeperdarker:emerald_from_smelting_gloomslate_emerald_ore",
    "deeperdarker:gold_ingot_from_smelting_gloomslate_gold_ore",
    "deeperdarker:iron_ingot_from_smelting_gloomslate_iron_ore",
    "deeperdarker:lapis_lazuli_from_smelting_gloomslate_lapis_ore",
    "deeperdarker:redstone_from_smelting_gloomslate_redstone_ore",
];

/// The 8 blasting ore recipes carried from the jar (100 ticks
/// each), the blast-furnace twins of the smelting rows.
pub const ORELINE_BLASTING_RECIPE_IDS: &[&str] = &[
    "deeperdarker:coal_from_blasting_gloomslate_coal_ore",
    "deeperdarker:copper_ingot_from_blasting_gloomslate_copper_ore",
    "deeperdarker:diamond_from_blasting_gloomslate_diamond_ore",
    "deeperdarker:emerald_from_blasting_gloomslate_emerald_ore",
    "deeperdarker:gold_ingot_from_blasting_gloomslate_gold_ore",
    "deeperdarker:iron_ingot_from_blasting_gloomslate_iron_ore",
    "deeperdarker:lapis_lazuli_from_blasting_gloomslate_lapis_ore",
    "deeperdarker:redstone_from_blasting_gloomslate_redstone_ore",
];

/// The shaped `gloomslate_light` recipe carried from the jar:
/// 4 `gloomslate` in a cross around 1 `sculk_gleam`.
pub const ORELINE_LIGHT_RECIPE_ID: &str = "deeperdarker:gloomslate_light";

/// Recipe types recorded-not-carried this slice: the jar's
/// `gloomslate_pot` recipe is the custom
/// `deeperdarker:gloomslate_pot_recipe` type carrying no
/// ingredient/result, and the pin registers no such loader
/// (0 grep hits over the pin crates), so emitting it would ship
/// dead data. The pot block itself is carried.
pub const ORELINE_BLOCKED_RECIPE_TYPES: &[&str] = &["deeperdarker:gloomslate_pot_recipe"];

/// New blocks declared this slice (the sculk-stone variants + sculk
/// ores): 19 blockstates measured from the jar — the 15 variant
/// forms (`sculk_stone_slab/stairs/wall`, cobbled/polished/brick
/// sculk slab/stairs/wall, `cut_sculk_stone_slab/stairs`,
/// `sculk_stone_tile_wall`) and the 4 remaining `sculk_stone_*_ore`
/// blocks (coal, emerald, lapis, redstone). The other sculk bases
/// and variants were declared in slice 2.
pub const SCULKVAR_NEW_BLOCK_IDS: &[&str] = &[
    "deeperdarker:sculk_stone_slab",
    "deeperdarker:sculk_stone_stairs",
    "deeperdarker:sculk_stone_wall",
    "deeperdarker:cobbled_sculk_stone_slab",
    "deeperdarker:cobbled_sculk_stone_stairs",
    "deeperdarker:cobbled_sculk_stone_wall",
    "deeperdarker:polished_sculk_stone_slab",
    "deeperdarker:polished_sculk_stone_stairs",
    "deeperdarker:polished_sculk_stone_wall",
    "deeperdarker:sculk_stone_brick_slab",
    "deeperdarker:sculk_stone_brick_stairs",
    "deeperdarker:sculk_stone_brick_wall",
    "deeperdarker:cut_sculk_stone_slab",
    "deeperdarker:cut_sculk_stone_stairs",
    "deeperdarker:sculk_stone_tile_wall",
    "deeperdarker:sculk_stone_coal_ore",
    "deeperdarker:sculk_stone_emerald_ore",
    "deeperdarker:sculk_stone_lapis_ore",
    "deeperdarker:sculk_stone_redstone_ore",
];

/// The 15 shaped sculk-variant recipes carried from the jar, by
/// output id (the file name is the output id for each).
pub const SCULKVAR_SHAPED_RECIPE_IDS: &[&str] = &[
    "deeperdarker:cobbled_sculk_stone_slab",
    "deeperdarker:cobbled_sculk_stone_stairs",
    "deeperdarker:cobbled_sculk_stone_wall",
    "deeperdarker:cut_sculk_stone_slab",
    "deeperdarker:cut_sculk_stone_stairs",
    "deeperdarker:polished_sculk_stone_slab",
    "deeperdarker:polished_sculk_stone_stairs",
    "deeperdarker:polished_sculk_stone_wall",
    "deeperdarker:sculk_stone_brick_slab",
    "deeperdarker:sculk_stone_brick_stairs",
    "deeperdarker:sculk_stone_brick_wall",
    "deeperdarker:sculk_stone_slab",
    "deeperdarker:sculk_stone_stairs",
    "deeperdarker:sculk_stone_tile_wall",
    "deeperdarker:sculk_stone_wall",
];

/// The 28 stonecutting recipes carried from the jar, by recipe id.
pub const SCULKVAR_STONECUTTING_RECIPE_IDS: &[&str] = &[
    "deeperdarker:cobbled_sculk_stone_slab_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:cobbled_sculk_stone_stairs_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:cobbled_sculk_stone_wall_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:cut_sculk_stone_slab_from_cut_sculk_stone_stonecutting",
    "deeperdarker:cut_sculk_stone_slab_from_smooth_sculk_stone_stonecutting",
    "deeperdarker:cut_sculk_stone_stairs_from_cut_sculk_stone_stonecutting",
    "deeperdarker:cut_sculk_stone_stairs_from_smooth_sculk_stone_stonecutting",
    "deeperdarker:polished_sculk_stone_slab_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:polished_sculk_stone_slab_from_polished_sculk_stone_stonecutting",
    "deeperdarker:polished_sculk_stone_stairs_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:polished_sculk_stone_stairs_from_polished_sculk_stone_stonecutting",
    "deeperdarker:polished_sculk_stone_wall_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:polished_sculk_stone_wall_from_polished_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_brick_slab_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_brick_slab_from_polished_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_brick_slab_from_sculk_stone_bricks_stonecutting",
    "deeperdarker:sculk_stone_brick_stairs_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_brick_stairs_from_polished_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_brick_stairs_from_sculk_stone_bricks_stonecutting",
    "deeperdarker:sculk_stone_brick_wall_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_brick_wall_from_polished_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_brick_wall_from_sculk_stone_bricks_stonecutting",
    "deeperdarker:sculk_stone_slab_from_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_stairs_from_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_tile_wall_from_cobbled_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_tile_wall_from_polished_sculk_stone_stonecutting",
    "deeperdarker:sculk_stone_tile_wall_from_sculk_stone_tiles_stonecutting",
    "deeperdarker:sculk_stone_wall_from_sculk_stone_stonecutting",
];

/// The 4 smelting recipes carried for the new sculk ores (200 ticks
/// each), to their parsed vanilla drops.
pub const SCULKVAR_SMELTING_RECIPE_IDS: &[&str] = &[
    "deeperdarker:coal_from_smelting_sculk_stone_coal_ore",
    "deeperdarker:emerald_from_smelting_sculk_stone_emerald_ore",
    "deeperdarker:lapis_lazuli_from_smelting_sculk_stone_lapis_ore",
    "deeperdarker:redstone_from_smelting_sculk_stone_redstone_ore",
];

/// The 4 blasting recipes carried for the new sculk ores (100 ticks
/// each), the blast-furnace twins of the smelting rows.
pub const SCULKVAR_BLASTING_RECIPE_IDS: &[&str] = &[
    "deeperdarker:coal_from_blasting_sculk_stone_coal_ore",
    "deeperdarker:emerald_from_blasting_sculk_stone_emerald_ore",
    "deeperdarker:lapis_lazuli_from_blasting_sculk_stone_lapis_ore",
    "deeperdarker:redstone_from_blasting_sculk_stone_redstone_ore",
];

/// Recipe types recorded-not-carried this slice: the jar's 26
/// Mekanism compatibility recipes outputting these blocks
/// (15 `mekanism:crushing` + 11 `mekanism:enriching`) belong to
/// Mekanism, which this port does not carry, and the pin registers
/// no such loaders (0 grep hits over the pin crates).
pub const SCULKVAR_BLOCKED_RECIPE_TYPES: &[&str] = &["mekanism:crushing", "mekanism:enriching"];

/// New blocks declared this slice (the sculk grime line): 5
/// blockstates measured from the jar — `sculk_grime`,
/// `sculk_grime_bricks` (plural base) and the singular-brick
/// `sculk_grime_brick_slab/stairs/wall` forms. `sculk_jaw` is
/// not in this list (blocked, no block entity).
pub const GRIME_NEW_BLOCK_IDS: &[&str] = &[
    "deeperdarker:sculk_grime",
    "deeperdarker:sculk_grime_bricks",
    "deeperdarker:sculk_grime_brick_slab",
    "deeperdarker:sculk_grime_brick_stairs",
    "deeperdarker:sculk_grime_brick_wall",
];

/// The 5 shaped grime recipes carried from the jar, by output id
/// (the file name is the output id for each).
pub const GRIME_SHAPED_RECIPE_IDS: &[&str] = &[
    "deeperdarker:sculk_grime",
    "deeperdarker:sculk_grime_bricks",
    "deeperdarker:sculk_grime_brick_slab",
    "deeperdarker:sculk_grime_brick_stairs",
    "deeperdarker:sculk_grime_brick_wall",
];

/// The 3 stonecutting grime recipes carried from the jar, by
/// recipe id (each cuts one variant from `sculk_grime_bricks`).
pub const GRIME_STONECUTTING_RECIPE_IDS: &[&str] = &[
    "deeperdarker:sculk_grime_brick_slab_from_sculk_grime_bricks_stonecutting",
    "deeperdarker:sculk_grime_brick_stairs_from_sculk_grime_bricks_stonecutting",
    "deeperdarker:sculk_grime_brick_wall_from_sculk_grime_bricks_stonecutting",
];

/// The 1 smelting recipe carried for the grime chain (200 ticks,
/// `grime_ball` -> `grime_brick`; both items declared since
/// slice 3, this leg completes the chain to the bricks).
pub const GRIME_SMELTING_RECIPE_IDS: &[&str] = &["deeperdarker:grime_brick"];

/// New blocks declared this slice (the glowing vegetation set): the
/// 6 blockstates measured from the jar — `glowing_flowers`,
/// `glowing_grass`, `glowing_roots`, `glowing_roots_plant`,
/// `glowing_vines`, `glowing_vines_plant`. `sculk_jaw` is not in
/// this list (blocked, no block entity).
pub const GLOWINGVEG_NEW_BLOCK_IDS: &[&str] = &[
    "deeperdarker:glowing_flowers",
    "deeperdarker:glowing_grass",
    "deeperdarker:glowing_roots",
    "deeperdarker:glowing_roots_plant",
    "deeperdarker:glowing_vines",
    "deeperdarker:glowing_vines_plant",
];

/// The 1 new item declared this slice: `bloom_berries`, the drop of
/// the jar's `glowing_vines_plant` loot table (berries state).
pub const GLOWINGVEG_NEW_ITEM_IDS: &[&str] = &["deeperdarker:bloom_berries"];

/// Recipes carried for this family: none. The jar walk (every
/// `recipe/**` file, compatibility subtrees included) measured 0
/// recipes naming any of the 6 ids, by output or by body.
pub const GLOWINGVEG_RECIPE_IDS: &[&str] = &[];

/// Behaviour verdicts recorded-not-carried this slice: the glowing
/// blocks' light levels live only in the jar's registration code
/// (no data file carries them and the campaign does not read
/// bytecode bodies), so the blocks carry their templates' emission
/// (0) and the levels stay blocked. Growth/bonemeal/berry-pick ride
/// the vine templates' behaviour classes and climbing rides the
/// `climbable` tag — pin surfaces measured in the slice-10 notes.
pub const GLOWINGVEG_BLOCKED_BEHAVIOURS: &[&str] = &["blocked(no-measured-light-level)"];

/// New blocks declared this slice (the lite-block pair): the 2
/// blockstates measured from the jar — `lite_block` and
/// `bordered_lite_block`, both `""`-variant `cube_all` forms on plain
/// vanilla `Block` registrations (`DDBlocks` declares both as
/// `DeferredBlock<Block>`; no dedicated lite class exists in the jar).
pub const LITEBLOCKS_NEW_BLOCK_IDS: &[&str] = &[
    "deeperdarker:lite_block",
    "deeperdarker:bordered_lite_block",
];

/// The 1 new item declared this slice: `lite`, the standalone item
/// the jar registers in `DDItems` as `DeferredItem<Item>` (item model
/// `minecraft:item/generated`, lang "Lite"). Slice 7 recorded it
/// undeclared because `enriched_gloomslate_bricks` loot drops it;
/// declaring it also lets that loot table be carried faithfully.
pub const LITEBLOCKS_NEW_ITEM_IDS: &[&str] = &["deeperdarker:lite"];

/// The 3 lite recipes carried from the jar, by recipe id: the
/// 2x2 `lite_block` compression, the shapeless `lite_block` ->
/// 4 `lite` decompression, and the bordered cross (4 `gloomslate`
/// around 1 `lite_block`).
pub const LITEBLOCKS_RECIPE_IDS: &[&str] = &[
    "deeperdarker:bordered_lite_block",
    "deeperdarker:lite",
    "deeperdarker:lite_block",
];

/// Behaviour verdicts recorded-not-carried this slice: the lite
/// blocks' light levels live only in the jar's registration code
/// (no data file carries them and the campaign does not read
/// bytecode bodies), so the blocks carry their templates' emission
/// (0) and the levels stay blocked, the slice-10 precedent.
pub const LITEBLOCKS_BLOCKED_BEHAVIOURS: &[&str] = &["blocked(no-measured-light-level)"];

/// New blocks declared this slice (the gloomy-sculk / soundproof-glass
/// pair): the 2 blockstates measured from the jar — `gloomy_sculk`
/// and `soundproof_glass`, both `""`-variant `cube_all` forms.
/// `DDBlocks` declares both as `DeferredBlock<Block>` (javap
/// signature listing); a dedicated `GloomySculkBlock` class exists
/// in the jar (extends `SculkBlock`, implements `BonemealableBlock`
/// and `SculkBehaviour`) but no `DDBlocks` registration signature
/// names it. `sculk_jaw` is not in this list (blocked, no block
/// entity).
pub const GLOOMGLASS_NEW_BLOCK_IDS: &[&str] =
    &["deeperdarker:gloomy_sculk", "deeperdarker:soundproof_glass"];

/// The 1 recipe carried for this pair: the shaped
/// `soundproof_glass` cross (4 `soul_dust` around 1 `glass` -> 2).
/// `gloomy_sculk` has no crafting recipe in the jar (its only
/// recipe-subtree hit is a PneumaticCraft heat-properties entry).
pub const GLOOMGLASS_RECIPE_IDS: &[&str] = &["deeperdarker:soundproof_glass"];

/// Behaviour and recipe verdicts recorded-not-carried this slice:
/// both blocks' light levels live only in registration code (no jar
/// data file carries them; bytecode bodies are not read), so the
/// blocks carry their templates' emission (0), the slice-10/11
/// precedent; `GloomySculkBlock.performBonemeal`'s custom spread
/// (signature-measured only) has no pin expression, so it stays
/// blocked while the sculk template's class behaviour rides the
/// declaration; and the jar's one `gloomy_sculk` recipe-subtree
/// entry is a `pneumaticcraft:heat_properties` compatibility file
/// (0 pin hits for that type), recorded-not-carried.
pub const GLOOMGLASS_BLOCKED_BEHAVIOURS: &[&str] = &[
    "blocked(no-measured-light-level)",
    "blocked(no-gloomy-sculk-bonemeal-spread)",
    "blocked(pneumaticcraft:heat_properties)",
];

/// New blocks declared this slice (the gloomy-grass / ice-lily
/// pair): the 2 blockstates measured from the jar —
/// `gloomy_grass` (no-state cross form, shears-only loot) and
/// `ice_lily` (`has_flower=false/true` pad+flower forms,
/// survives-explosion loot). Both are dedicated `BushBlock`
/// subclasses registered as plain `DeferredBlock<Block>` in
/// `DDBlocks` (javap signature listing). `gloomy_grass` rides
/// the no-property `minecraft:short_grass` template;
/// `ice_lily` rides `minecraft:lily_pad` plus its own
/// `has_flower` boolean through the pin's `state_properties`
/// channel (no vanilla template carries that property).
/// `sculk_jaw` is not in this list (blocked, no block entity).
pub const GRASSLILY_NEW_BLOCK_IDS: &[&str] =
    &["deeperdarker:gloomy_grass", "deeperdarker:ice_lily"];

/// Recipes carried for this pair: none. The jar walk (every
/// `recipe/**` file, compatibility subtrees included) measured
/// 0 recipes naming either id, by output or by body — the pair
/// is worldgen/loot-obtained in the jar, not crafted.
pub const GRASSLILY_RECIPE_IDS: &[&str] = &[];

/// Behaviour verdicts recorded-not-carried this slice: both
/// blocks' light levels live only in registration code (no jar
/// data file carries them; bytecode bodies are not read), so
/// the blocks carry their templates' emission (0), the
/// slice-10/11/12 precedent; both dedicated classes override
/// `mayPlaceOn` (signature-measured), so their custom
/// placement soils stay blocked while the template soils ride
/// the declarations; and `IceLilyBlock`'s `useItemOn` /
/// `entityInside` custom interactions (signature presence
/// only) have no pin expression claimed, while the
/// `has_flower` form itself is carried as data.
pub const GRASSLILY_BLOCKED_BEHAVIOURS: &[&str] = &[
    "blocked(no-measured-light-level)",
    "blocked(no-gloomy-grass-placement-soil)",
    "blocked(no-ice-lily-placement-soil)",
    "blocked(no-ice-lily-use-item-on)",
    "blocked(no-ice-lily-entity-inside)",
];

/// New blocks declared this slice (the gloomy-cactus /
/// lily-flower pair): the 2 blockstates measured from the jar —
/// `gloomy_cactus` (`""`-variant over its inherited `age`
/// states, survives-explosion loot; dedicated `CactusBlock`
/// subclass, `DDBlocks` plain `DeferredBlock<Block>`) and
/// `lily_flower` (`""`-variant, `waterlogged` form,
/// survives-explosion loot; dedicated `FlowerBlock` subclass
/// with a static `WATERLOGGED` property, also plain
/// `DeferredBlock<Block>`). `gloomy_cactus` rides the
/// `minecraft:cactus` template (its state set is exactly
/// `{age}` and its growth/prick behaviour is the pin's
/// `CactusBlock` class behaviour, which the jar class inherits
/// without a tick override); `lily_flower` rides
/// `minecraft:poppy` plus its own `waterlogged` boolean through
/// the pin's `state_properties` channel (no `FlowerBlock`
/// template carries that property). `sculk_jaw` is not in this
/// list (blocked, no block entity).
pub const CACTUSFLOWER_NEW_BLOCK_IDS: &[&str] =
    &["deeperdarker:gloomy_cactus", "deeperdarker:lily_flower"];

/// Recipes carried for this pair: exactly 1. The jar walk (every
/// `recipe/**` file in every namespace, 389 files) found one
/// recipe naming either id — the vanilla-namespace smelting
/// `minecraft:orange_dye` (1 `gloomy_cactus` -> 1 orange dye).
/// The packager refuses vanilla-namespace recipe files
/// (measured), so it is carried in the mod's own namespace as
/// `deeperdarker:orange_dye_from_gloomy_cactus` (deviation:
/// the recipe id differs from the jar's). `lily_flower` has no
/// jar recipe.
pub const CACTUSFLOWER_RECIPE_IDS: &[&str] = &["deeperdarker:orange_dye_from_gloomy_cactus"];

/// Behaviour verdicts recorded-not-carried this slice: both
/// blocks' light levels live only in registration code (no jar
/// data file carries them; bytecode bodies are not read), so
/// the blocks carry their templates' emission (0), the
/// slice-10/11/12/13 precedent; both dedicated classes override
/// their survival rules (`canSurvive` / `mayPlaceOn`,
/// signature-measured), so their custom placement soils stay
/// blocked while the template soils ride; `LilyFlowerBlock`
/// has no `useItemOn` — its custom interaction is
/// `LilyFlowerItem.useOn` on the item side (signature only,
/// body unread), distinct from `IceLilyBlock`'s blocked
/// block-side `useItemOn`, and stays blocked with no pin
/// expression claimed; and the flower's suspicious-stew effect
/// identity lives in unread registration code, so the poppy
/// template's effect rides.
pub const CACTUSFLOWER_BLOCKED_BEHAVIOURS: &[&str] = &[
    "blocked(no-measured-light-level)",
    "blocked(no-gloomy-cactus-placement-soil)",
    "blocked(no-lily-flower-placement-soil)",
    "blocked(no-lily-flower-item-use-on)",
    "blocked(no-measured-lily-flower-effect)",
];

/// New blocks declared this slice (three of the remaining-4 row):
/// the 3 blockstates measured from the jar — `gloomy_geyser`
/// (`""`-variant, cube_top model, silk-only loot; dedicated
/// `GeyserBlock`, `DDBlocks` `DeferredBlock<GeyserBlock>`) and
/// `infested_sculk` (`""`-variant, jar sculk model, silk-pool loot
/// naming `minecraft:sculk`; dedicated `InfestedSculkBlock`,
/// plain `DeferredBlock<Block>`) ride the property-free
/// `minecraft:sculk` template (the slice-12 `gloomy_sculk`
/// precedent); `porous_sculk_gleam` (`gel_level=0..6` variants,
/// survives-explosion loot; dedicated `PorousSculkGleamBlock`
/// with a static `GEL_LEVEL` integer property, plain
/// `DeferredBlock<Block>`) rides `minecraft:sculk` plus its own
/// `gel_level` enum `0..6` through the pin's `state_properties`
/// channel (no vanilla template carries that property).
/// `sculk_jaw` is not in this list (blocked whole: a
/// `BaseEntityBlock` whose XP-stealing block entity is its
/// behaviour core — `blocked(no-sculk-jaw-block-entity)`).
pub const REMAINING4_NEW_BLOCK_IDS: &[&str] = &[
    "deeperdarker:gloomy_geyser",
    "deeperdarker:infested_sculk",
    "deeperdarker:porous_sculk_gleam",
];

/// Recipes carried for this row: none. The jar walk (every
/// `recipe/**` file in every namespace, 389 files) found exactly
/// one recipe naming a carried id — the pneumaticcraft
/// heat-properties compat entry for `gloomy_geyser`, whose type
/// no pin loader registers (0 hits over the pin crates and SDK
/// api-source), recorded-not-carried below.
/// `infested_sculk` and `porous_sculk_gleam` have no jar recipe.
pub const REMAINING4_RECIPE_IDS: &[&str] = &[];

/// Behaviour verdicts recorded-not-carried this slice: all three
/// blocks' light levels live only in registration code (no jar
/// data file carries them; bytecode bodies are not read), so
/// they carry their template's emission (0), the slice-10..14
/// precedent; `GeyserBlock`'s `animateTick`/`stepOn` pieces and
/// `InfestedSculkBlock`'s `stepOn`/`spawnAfterBreak` pieces
/// (signature presence only) have no pin expression claimed;
/// `PorousSculkGleamBlock`'s `randomTick`, `useItemOn` (the
/// jar's shear-scrape subtitle is its only interaction evidence)
/// and gel_level-driven analog output likewise stay blocked
/// while the `gel_level` state form itself is carried as data;
/// and `sculk_jaw` stays blocked whole on its block entity.
pub const REMAINING4_BLOCKED_BEHAVIOURS: &[&str] = &[
    "blocked(no-measured-light-level)",
    "blocked(no-geyser-animate-tick)",
    "blocked(no-geyser-step-on)",
    "blocked(pneumaticcraft:heat_properties)",
    "blocked(no-infested-sculk-step-on)",
    "blocked(no-infested-sculk-spawn-after-break)",
    "blocked(no-porous-sculk-gleam-random-tick)",
    "blocked(no-porous-sculk-gleam-use-item-on)",
    "blocked(no-porous-sculk-gleam-analog-output)",
    "blocked(no-sculk-jaw-block-entity)",
];

/// New block declared this slice (the last of the 149 jar
/// blockstates): `sculk_jaw` (`biting=false/true` blockstate
/// variants on cube_top models; the jar worldgen ore feature
/// names the full state set {biting=false, can_bite=true}).
/// Dedicated `SculkJawBlock extends BaseEntityBlock` (plain
/// `DeferredBlock<Block>` in `DDBlocks`) with
/// `SculkJawBlockEntity` XP steal/store. The declaration rides
/// the property-free `minecraft:sculk` template plus its own
/// `biting`/`can_bite` booleans through the pin's
/// `state_properties` channel (no vanilla template carries
/// either property); the block-entity pieces stay blocked per
/// piece below (pin surfaces exist by symbol, but the exact
/// trigger/amount/delay semantics live in unread bytecode
/// bodies — derivation-absent, slices 10-15 precedent).
pub const SCULKJAW_NEW_BLOCK_IDS: &[&str] = &["deeperdarker:sculk_jaw"];

/// Recipes carried for this block: none. The jar walk (every
/// `recipe/**` file in every namespace) found 0 recipes naming
/// `sculk_jaw`.
pub const SCULKJAW_RECIPE_IDS: &[&str] = &[];

/// Behaviour verdicts recorded-not-carried this slice: the
/// block's light level lives only in registration code (no jar
/// data file carries it; bytecode bodies are not read), so it
/// carries the template's emission (0), the slice-10..15
/// precedent; and the pieces the pin's write surface cannot
/// carry stay blocked: the step-on hook is listen-only with no
/// host (`blocked(no-sculk-jaw-step-on)`), the XP steal needs a
/// player handle the entity-inside host does not expose and a
/// total-experience setter the XP host does not offer
/// (`blocked(no-sculk-jaw-xp-steal)`,
/// `blocked(no-player-total-experience-setter)`), and the
/// on-remove XP pop has no surface
/// (`blocked(no-sculk-jaw-on-remove)`). The BE type + XP store,
/// the entity-inside bite damage and the scheduled-tick re-arm are
/// implemented (slices 20's native part).
pub const SCULKJAW_BLOCKED_BEHAVIOURS: &[&str] = &[
    "blocked(no-measured-light-level)",
    "blocked(no-sculk-jaw-step-on)",
    "blocked(no-sculk-jaw-xp-steal)",
    "blocked(no-player-total-experience-setter)",
    "blocked(no-sculk-jaw-on-remove)",
];

/// The sculk jaw's bite damage, derived from the v1.4.1 source (slice 20):
/// `SculkJawBlock.stepOn` and `entityInside` both hurt a living entity for 3
/// with the mod's `bite` damage type.
pub const SCULKJAW_BITE_DAMAGE: f32 = 3.0;

/// The XP one bite steals: both call sites pass 4 to
/// `SculkJawBlockEntity.stealXP(player, 4)` (slice 20 derivation).
pub const SCULKJAW_BITE_XP: i32 = 4;

/// The scheduled-tick delay a bite sets: `level.scheduleTick(pos, this, 35)`;
/// the tick clears `biting` (slice 20 derivation).
pub const SCULKJAW_BITE_TICKS: i32 = 35;

/// What `SculkJawBlockEntity.stealXP` takes from a player and keeps.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct XpTake {
    /// Points taken from the player.
    pub taken: i32,
    /// The block entity's stored XP after the take.
    pub stored_after: i32,
}

/// `SculkJawBlockEntity.stealXP(player, 4)`: a player at level 0 with fewer
/// than 4 total points loses all they have, otherwise exactly 4 points. The
/// caller zeroes the total in the first case and gives -4 points in the
/// second (slice 20 derivation).
#[must_use]
pub fn steal_xp(stored: i32, level: i32, total: i32) -> XpTake {
    let taken = if level == 0 && total < SCULKJAW_BITE_XP {
        total.max(0)
    } else {
        SCULKJAW_BITE_XP
    };
    XpTake {
        taken,
        stored_after: stored.saturating_add(taken),
    }
}

/// Whether a contact bites, from `SculkJawBlock.stepOn`'s guards: a creative
/// or crouching player and a monster in the `deeperdarker:sculk` tag are
/// skipped; the jaw must have `can_bite` and the entity must be living.
#[must_use]
pub fn step_bites(
    can_bite: bool,
    living: bool,
    player: bool,
    creative: bool,
    crouching: bool,
    sculk_monster: bool,
) -> bool {
    if player && (creative || crouching) {
        return false;
    }
    if sculk_monster {
        return false;
    }
    can_bite && living
}

/// `SculkJawBlock.entityInside` has no `can_bite`/`biting` guard: any living
/// entity inside is hurt.
#[must_use]
pub fn inside_hurts(living: bool) -> bool {
    living
}

/// The scheduled tick's action: a biting jaw clears `biting`; a non-biting
/// one has nothing to do.
#[must_use]
pub fn clears_biting_on_tick(biting: bool) -> Option<bool> {
    biting.then_some(false)
}

/// The block an axe strips `id` into, if `id` is a strippable echo
/// wood/stem block (the jar's vanilla axe pairing). The pin has no
/// content-level strip mapping for mod blocks, so the glue in
/// `lib.rs` applies this pairing on axe use.
#[must_use]
pub fn strip_target(id: &str) -> Option<&'static str> {
    match id {
        "deeperdarker:echo_log" => Some("deeperdarker:stripped_echo_log"),
        "deeperdarker:echo_wood" => Some("deeperdarker:stripped_echo_wood"),
        "deeperdarker:blooming_stem" => Some("deeperdarker:stripped_blooming_stem"),
        _ => None,
    }
}

/// Whether `id` is a vanilla axe item (the strip interaction's tool).
#[must_use]
pub fn is_axe(id: &str) -> bool {
    id.starts_with("minecraft:") && id.ends_with("_axe")
}

/// Degradation rules whose input block is `id`, in jar order.
#[must_use]
pub fn rules_for_block(id: &str) -> Vec<&'static DegradationRule> {
    DEGRADATION_RULES
        .iter()
        .filter(|r| r.input_block == id)
        .collect()
}

/// One smithing-table transformation of the warden/resonarium gear family:
/// template + base + addition -> result, exactly the jar's
/// `minecraft:smithing_transform` recipes.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct GearSmithing {
    /// The smithing template the recipe requires.
    pub template: &'static str,
    /// The item in the base slot.
    pub base: &'static str,
    /// The item in the addition slot.
    pub addition: &'static str,
    /// The item the result slot shows.
    pub result: &'static str,
}

/// Every smithing transformation the family ships (the jar's 18 smithing
/// recipes: 9 warden gear from netherite, 9 resonarium gear from diamond).
pub const GEAR_SMITHING: &[GearSmithing] = &[
    GearSmithing {
        template: "deeperdarker:warden_upgrade_smithing_template",
        base: "minecraft:netherite_helmet",
        addition: "deeperdarker:reinforced_echo_shard",
        result: "deeperdarker:warden_helmet",
    },
    GearSmithing {
        template: "deeperdarker:warden_upgrade_smithing_template",
        base: "minecraft:netherite_chestplate",
        addition: "deeperdarker:reinforced_echo_shard",
        result: "deeperdarker:warden_chestplate",
    },
    GearSmithing {
        template: "deeperdarker:warden_upgrade_smithing_template",
        base: "minecraft:netherite_leggings",
        addition: "deeperdarker:reinforced_echo_shard",
        result: "deeperdarker:warden_leggings",
    },
    GearSmithing {
        template: "deeperdarker:warden_upgrade_smithing_template",
        base: "minecraft:netherite_boots",
        addition: "deeperdarker:reinforced_echo_shard",
        result: "deeperdarker:warden_boots",
    },
    GearSmithing {
        template: "deeperdarker:warden_upgrade_smithing_template",
        base: "minecraft:netherite_sword",
        addition: "deeperdarker:reinforced_echo_shard",
        result: "deeperdarker:warden_sword",
    },
    GearSmithing {
        template: "deeperdarker:warden_upgrade_smithing_template",
        base: "minecraft:netherite_axe",
        addition: "deeperdarker:reinforced_echo_shard",
        result: "deeperdarker:warden_axe",
    },
    GearSmithing {
        template: "deeperdarker:warden_upgrade_smithing_template",
        base: "minecraft:netherite_pickaxe",
        addition: "deeperdarker:reinforced_echo_shard",
        result: "deeperdarker:warden_pickaxe",
    },
    GearSmithing {
        template: "deeperdarker:warden_upgrade_smithing_template",
        base: "minecraft:netherite_shovel",
        addition: "deeperdarker:reinforced_echo_shard",
        result: "deeperdarker:warden_shovel",
    },
    GearSmithing {
        template: "deeperdarker:warden_upgrade_smithing_template",
        base: "minecraft:netherite_hoe",
        addition: "deeperdarker:reinforced_echo_shard",
        result: "deeperdarker:warden_hoe",
    },
    GearSmithing {
        template: "deeperdarker:resonarium_upgrade_smithing_template",
        base: "minecraft:diamond_helmet",
        addition: "deeperdarker:resonarium_plate",
        result: "deeperdarker:resonarium_helmet",
    },
    GearSmithing {
        template: "deeperdarker:resonarium_upgrade_smithing_template",
        base: "minecraft:diamond_chestplate",
        addition: "deeperdarker:resonarium_plate",
        result: "deeperdarker:resonarium_chestplate",
    },
    GearSmithing {
        template: "deeperdarker:resonarium_upgrade_smithing_template",
        base: "minecraft:diamond_leggings",
        addition: "deeperdarker:resonarium_plate",
        result: "deeperdarker:resonarium_leggings",
    },
    GearSmithing {
        template: "deeperdarker:resonarium_upgrade_smithing_template",
        base: "minecraft:diamond_boots",
        addition: "deeperdarker:resonarium_plate",
        result: "deeperdarker:resonarium_boots",
    },
    GearSmithing {
        template: "deeperdarker:resonarium_upgrade_smithing_template",
        base: "minecraft:diamond_sword",
        addition: "deeperdarker:resonarium_plate",
        result: "deeperdarker:resonarium_sword",
    },
    GearSmithing {
        template: "deeperdarker:resonarium_upgrade_smithing_template",
        base: "minecraft:diamond_axe",
        addition: "deeperdarker:resonarium_plate",
        result: "deeperdarker:resonarium_axe",
    },
    GearSmithing {
        template: "deeperdarker:resonarium_upgrade_smithing_template",
        base: "minecraft:diamond_pickaxe",
        addition: "deeperdarker:resonarium_plate",
        result: "deeperdarker:resonarium_pickaxe",
    },
    GearSmithing {
        template: "deeperdarker:resonarium_upgrade_smithing_template",
        base: "minecraft:diamond_shovel",
        addition: "deeperdarker:resonarium_plate",
        result: "deeperdarker:resonarium_shovel",
    },
    GearSmithing {
        template: "deeperdarker:resonarium_upgrade_smithing_template",
        base: "minecraft:diamond_hoe",
        addition: "deeperdarker:resonarium_plate",
        result: "deeperdarker:resonarium_hoe",
    },
];

/// Each carried armor piece's contribution: (id, armor points, toughness).
/// Upstream `DDArmorMaterials`: warden 4/9/7/4 defense, toughness 4;
/// resonarium 3/8/6/3, toughness 2.
pub const GEAR_ARMOR: &[(&str, u32, f64)] = &[
    ("deeperdarker:warden_helmet", 4, 4.0),
    ("deeperdarker:warden_chestplate", 9, 4.0),
    ("deeperdarker:warden_leggings", 7, 4.0),
    ("deeperdarker:warden_boots", 4, 4.0),
    ("deeperdarker:resonarium_helmet", 3, 2.0),
    ("deeperdarker:resonarium_chestplate", 8, 2.0),
    ("deeperdarker:resonarium_leggings", 6, 2.0),
    ("deeperdarker:resonarium_boots", 3, 2.0),
];

/// The result a smithing table shows for exactly this template/base/addition,
/// or `None` when no carried recipe matches the triple.
#[must_use]
pub fn smithing_result(template: &str, base: &str, addition: &str) -> Option<&'static str> {
    GEAR_SMITHING
        .iter()
        .find(|gear| gear.template == template && gear.base == base && gear.addition == addition)
        .map(|gear| gear.result)
}

/// The armor points a carried gear piece contributes.
#[must_use]
pub fn armor_points(id: &str) -> Option<u32> {
    GEAR_ARMOR
        .iter()
        .find(|(piece, _, _)| *piece == id)
        .map(|(_, points, _)| *points)
}

/// The armor toughness a carried armor piece contributes.
#[must_use]
pub fn armor_toughness(id: &str) -> Option<f64> {
    GEAR_ARMOR
        .iter()
        .find(|(piece, _, _)| *piece == id)
        .map(|(_, _, toughness)| *toughness)
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::HashSet;

    /// Build a world closure from frame cells; everything else is empty
    /// unless listed in `others`.
    fn world(frames: Vec<[i32; 3]>, others: &[[i32; 3]]) -> impl Fn([i32; 3]) -> Cell {
        let frames: HashSet<[i32; 3]> = frames.into_iter().collect();
        let others: HashSet<[i32; 3]> = others.iter().copied().collect();
        move |p| {
            if frames.contains(&p) {
                Cell::Frame
            } else if others.contains(&p) {
                Cell::Other
            } else {
                Cell::Empty
            }
        }
    }

    /// Frame cells for an X-plane portal: interior x 10..10+w, y 20..20+h, z 5.
    fn x_frame(w: i32, h: i32) -> Vec<[i32; 3]> {
        let mut v = Vec::new();
        for y in 19..=20 + h {
            v.push([9, y, 5]);
            v.push([10 + w, y, 5]);
        }
        for x in 9..=10 + w {
            v.push([x, 19, 5]);
            v.push([x, 20 + h, 5]);
        }
        v
    }

    fn z_frame(w: i32, h: i32) -> Vec<[i32; 3]> {
        let mut v = Vec::new();
        for y in 19..=20 + h {
            v.push([5, y, 9]);
            v.push([5, y, 10 + w]);
        }
        for z in 9..=10 + w {
            v.push([5, 19, z]);
            v.push([5, 20 + h, z]);
        }
        v
    }

    #[test]
    fn detects_an_x_frame_from_any_interior_cell() {
        let get = world(x_frame(3, 2), &[]);
        let g = find_portal([11, 21, 5], &get).expect("frame");
        assert_eq!(g.axis, Axis::X);
        assert_eq!(g.bottom_left, [10, 20, 5]);
        assert_eq!((g.width, g.height), (3, 2));
        assert_eq!(g.cells().len(), 6);
        assert!(g.cells().contains(&[12, 21, 5]));
    }

    #[test]
    fn detects_a_z_frame() {
        let get = world(z_frame(2, 4), &[]);
        let g = find_portal([5, 22, 11], &get).expect("frame");
        assert_eq!(g.axis, Axis::Z);
        assert_eq!(g.bottom_left, [5, 20, 10]);
        assert_eq!((g.width, g.height), (2, 4));
        assert_eq!(g.axis.property(), "z");
    }

    #[test]
    fn a_missing_top_frame_is_no_portal() {
        let mut frames = x_frame(2, 2);
        frames.retain(|p| *p != [10, 22, 5]);
        let get = world(frames, &[]);
        assert_eq!(find_portal([10, 20, 5], &get), None);
    }

    #[test]
    fn a_one_wide_gap_is_no_portal() {
        let get = world(x_frame(1, 2), &[]);
        assert_eq!(find_portal([10, 20, 5], &get), None);
    }

    #[test]
    fn a_blocked_interior_is_no_portal() {
        let get = world(x_frame(2, 2), &[[11, 21, 5]]);
        assert_eq!(find_portal([10, 20, 5], &get), None);
    }

    #[test]
    fn a_non_frame_side_is_no_portal() {
        let mut frames = x_frame(2, 2);
        frames.retain(|p| *p != [9, 21, 5]);
        let get = world(frames, &[]);
        assert_eq!(find_portal([10, 21, 5], &get), None);
    }

    #[test]
    fn only_the_heart_forms_portals() {
        assert!(is_heart("deeperdarker:heart_of_the_deep"));
        assert!(!is_heart("minecraft:stick"));
        assert!(!is_heart(""));
    }

    #[test]
    fn temple_counts_match_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 2): 46 ancient_temple .nbt templates
        // under data/deeperdarker/structure/ancient_temple/, 9 template
        // pool files (46 weighted elements in total).
        assert_eq!(TEMPLE_TEMPLATE_COUNT, 46);
        assert_eq!(TEMPLE_POOL_FILE_COUNT, 9);
        assert_eq!(TEMPLE_POOL_ELEMENT_COUNT, 46);
        assert_eq!(TEMPLE_BLOCK_IDS.len(), 23);
    }

    #[test]
    fn degradation_table_matches_the_jar_processor_list() {
        // ancient_temple_degradation.json: one minecraft:rule processor
        // with 29 rules (11 random_block_match, 18 random_blockstate_match
        // counting the vase and sculk_sensor rules).
        assert_eq!(DEGRADATION_RULES.len(), 29);
        let bricks: Vec<f32> = rules_for_block("minecraft:deepslate_bricks")
            .iter()
            .map(|r| r.probability)
            .collect();
        assert_eq!(bricks, vec![0.12, 0.09, 0.07]);
        let stairs: Vec<&DegradationRule> = rules_for_block("minecraft:deepslate_brick_stairs");
        assert_eq!(stairs.len(), 16);
        assert_eq!(stairs.iter().filter(|r| r.probability == 0.09).count(), 8);
        assert_eq!(stairs.iter().filter(|r| r.probability == 0.07).count(), 8);
        assert!(DEGRADATION_RULES.iter().any(|r| {
            r.input_block == "deeperdarker:ancient_vase"
                && r.output_block == "minecraft:air"
                && r.probability == 0.25
        }));
        assert!(DEGRADATION_RULES.iter().any(|r| {
            r.input_block == "deeperdarker:sculk_stone_diamond_ore"
                && r.output_block == "deeperdarker:sculk_stone"
                && r.probability == 0.7
        }));
        assert!(DEGRADATION_RULES.iter().any(|r| {
            r.input_block == "minecraft:diamond_block"
                && r.output_block == "deeperdarker:sculk_stone_diamond_ore"
                && r.probability == 0.5
        }));
    }

    #[test]
    fn loot_tables_and_union_match_the_jar_census() {
        // Jar 1.4.1 measured (slice 3): five chests/ancient_temple_*
        // tables, 52 rolled ids in union (12 deeperdarker: + 40
        // vanilla:), exactly one entry blocked (catalysis book).
        assert_eq!(LOOT_TABLE_IDS.len(), 5);
        assert_eq!(LOOT_DEEPERDARKER_UNION.len(), 12);
        assert_eq!(LOOT_VANILLA_UNION_COUNT, 40);
        assert_eq!(LOOT_BLOCKED_ENTRIES, &["deeperdarker:catalysis"]);
        // Every deeperdarker id the tables roll is declared by this
        // port: temple blocks from slices 1-2, plus this slice's new
        // items and the echo_log block. No entry may output an
        // unregistered item.
        for id in LOOT_DEEPERDARKER_UNION {
            let declared = TEMPLE_BLOCK_IDS.contains(id)
                || LOOT_NEW_ITEM_IDS.contains(id)
                || LOOT_NEW_BLOCK_IDS.contains(id)
                || *id == "deeperdarker:crystallized_amber";
            assert!(declared, "{id} is rolled but not declared");
        }
        // The pre-declared pair partitions out of the new families.
        assert!(TEMPLE_BLOCK_IDS.contains(&"deeperdarker:sculk_stone"));
        assert!(TEMPLE_BLOCK_IDS.contains(&"deeperdarker:crystallized_amber"));
        assert_eq!(LOOT_NEW_ITEM_IDS.len(), 9);
        assert_eq!(LOOT_NEW_BLOCK_IDS, &["deeperdarker:echo_log"]);
        for id in LOOT_NEW_ITEM_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
        }
    }

    #[test]
    fn echo_wood_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 4): 20 new blockstates in the echo
        // wood set (echo_log itself was declared in slice 3), 13 shaped/
        // shapeless recipes, the 4-id echo_logs tag, and 2 boat items
        // that stay blocked on entity registration.
        assert_eq!(ECHO_NEW_BLOCK_IDS.len(), 20);
        assert_eq!(ECHO_WOOD_RECIPE_IDS.len(), 13);
        assert_eq!(
            ECHO_LOGS_TAG_IDS,
            &[
                "deeperdarker:echo_log",
                "deeperdarker:echo_wood",
                "deeperdarker:stripped_echo_log",
                "deeperdarker:stripped_echo_wood",
            ]
        );
        // Every recipe output is a declared block of this slice (the
        // file name is the output id for all 13 in the jar).
        for recipe in ECHO_WOOD_RECIPE_IDS {
            let output = recipe
                .strip_prefix("deeperdarker:")
                .expect("namespaced recipe id");
            let declared = ECHO_NEW_BLOCK_IDS
                .iter()
                .any(|b| b.strip_prefix("deeperdarker:") == Some(output));
            assert!(declared, "{recipe} outputs an undeclared block");
        }
        // The new set is disjoint from slices 1-3 declarations except
        // echo_log, which the echo_logs tag already names.
        for id in ECHO_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!LOOT_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
        }
        assert!(ECHO_LOGS_TAG_IDS.contains(&"deeperdarker:echo_log"));
        // Boats are entity items: not blocks, not declared here.
        for boat in ECHO_BOAT_ITEM_IDS {
            assert!(!ECHO_NEW_BLOCK_IDS.contains(boat), "{boat} is not a block");
        }
        assert_eq!(ECHO_BOAT_ITEM_IDS.len(), 2);
    }

    #[test]
    fn axe_strip_mapping_matches_the_jar_wood_pairing() {
        assert_eq!(
            strip_target("deeperdarker:echo_log"),
            Some("deeperdarker:stripped_echo_log")
        );
        assert_eq!(
            strip_target("deeperdarker:echo_wood"),
            Some("deeperdarker:stripped_echo_wood")
        );
        assert_eq!(
            strip_target("deeperdarker:blooming_stem"),
            Some("deeperdarker:stripped_blooming_stem")
        );
        assert_eq!(strip_target("deeperdarker:echo_planks"), None);
        assert_eq!(strip_target("deeperdarker:bloom_planks"), None);
        assert_eq!(strip_target("minecraft:oak_log"), None);
        assert_eq!(strip_target(""), None);
    }

    #[test]
    fn bloom_wood_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 5): 18 bloom blockstates, 11
        // carryable recipes (bloom_planks shapeless from
        // #deeperdarker:bloom_stems plus the shaped/shapeless planks
        // family), the 2-id bloom_stems tag, and 2 boat items that
        // stay blocked on entity registration.
        assert_eq!(BLOOM_NEW_BLOCK_IDS.len(), 18);
        assert!(BLOOM_NEW_BLOCK_IDS.contains(&"deeperdarker:blooming_stem"));
        assert!(BLOOM_NEW_BLOCK_IDS.contains(&"deeperdarker:blooming_moss_block"));
        assert!(BLOOM_NEW_BLOCK_IDS.contains(&"deeperdarker:potted_blooming_stem"));
        assert!(BLOOM_NEW_BLOCK_IDS.contains(&"deeperdarker:blooming_sculk_stone"));
        assert_eq!(BLOOM_WOOD_RECIPE_IDS.len(), 11);
        assert_eq!(
            BLOOM_STEMS_TAG_IDS,
            &[
                "deeperdarker:blooming_stem",
                "deeperdarker:stripped_blooming_stem",
            ]
        );
        // Every recipe output is a declared block of this slice.
        for recipe in BLOOM_WOOD_RECIPE_IDS {
            let output = recipe
                .strip_prefix("deeperdarker:")
                .expect("namespaced recipe id");
            let declared = BLOOM_NEW_BLOCK_IDS
                .iter()
                .any(|b| b.strip_prefix("deeperdarker:") == Some(output));
            assert!(declared, "{recipe} outputs an undeclared block");
        }
        // Disjoint from slices 1-4 declarations.
        for id in BLOOM_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!ECHO_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!LOOT_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
        }
        for boat in BLOOM_BOAT_ITEM_IDS {
            assert!(!BLOOM_NEW_BLOCK_IDS.contains(boat), "{boat} is not a block");
        }
        assert_eq!(BLOOM_BOAT_ITEM_IDS.len(), 2);
    }

    #[test]
    fn dressed_stone_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 6): 26 new dressed gloomslate
        // blockstates (gloomslate/cobbled/polished/brick variant forms
        // plus cut/smooth/tiles/chiseled bases and their variants),
        // 25 shaped + 46 stonecutting + 2 smelting recipes carried.
        assert_eq!(DRESSED_NEW_BLOCK_IDS.len(), 26);
        assert!(DRESSED_NEW_BLOCK_IDS.contains(&"deeperdarker:cut_gloomslate"));
        assert!(DRESSED_NEW_BLOCK_IDS.contains(&"deeperdarker:smooth_gloomslate"));
        assert!(DRESSED_NEW_BLOCK_IDS.contains(&"deeperdarker:gloomslate_tiles"));
        assert!(DRESSED_NEW_BLOCK_IDS.contains(&"deeperdarker:chiseled_gloomslate"));
        assert!(DRESSED_NEW_BLOCK_IDS.contains(&"deeperdarker:polished_gloomslate_slab"));
        assert!(DRESSED_NEW_BLOCK_IDS.contains(&"deeperdarker:gloomslate_brick_fence"));
        assert_eq!(DRESSED_SHAPED_RECIPE_IDS.len(), 25);
        assert_eq!(DRESSED_STONECUTTING_RECIPE_IDS.len(), 46);
        assert_eq!(
            DRESSED_SMELTING_RECIPE_IDS,
            &["deeperdarker:gloomslate", "deeperdarker:smooth_gloomslate"]
        );
        // Every recipe output is a declared block: a new dressed block
        // or a pre-existing base (polished/bricks/gloomslate). The
        // file name is the output for shaped/smelting, and the output
        // plus a `_from_..._stonecutting` suffix for stonecutting.
        let declared: Vec<&str> = DRESSED_NEW_BLOCK_IDS
            .iter()
            .copied()
            .chain([
                "deeperdarker:polished_gloomslate",
                "deeperdarker:gloomslate_bricks",
                "deeperdarker:gloomslate",
            ])
            .collect();
        for recipe in DRESSED_SHAPED_RECIPE_IDS
            .iter()
            .chain(DRESSED_SMELTING_RECIPE_IDS)
        {
            assert!(declared.contains(recipe), "{recipe} outputs undeclared");
        }
        for recipe in DRESSED_STONECUTTING_RECIPE_IDS {
            let out = recipe.split("_from_").next().expect("stonecutting suffix");
            assert!(declared.contains(&out), "{recipe} outputs undeclared {out}");
        }
        // Disjoint from slices 1-5 declarations.
        for id in DRESSED_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!ECHO_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!BLOOM_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!LOOT_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
        }
    }

    #[test]
    fn oreline_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 7): 11 new oreline blockstates
        // (8 gloomslate_*_ore, enriched_gloomslate_bricks,
        // gloomslate_light, gloomslate_pot), 8 smelting + 8 blasting
        // ore recipes to their parsed vanilla drops, 1 shaped
        // gloomslate_light recipe, and the custom pot recipe type
        // recorded-not-carried (no pin loader, no ingredient/result
        // in the jar file).
        assert_eq!(ORELINE_NEW_BLOCK_IDS.len(), 11);
        assert!(ORELINE_NEW_BLOCK_IDS.contains(&"deeperdarker:gloomslate_iron_ore"));
        assert!(ORELINE_NEW_BLOCK_IDS.contains(&"deeperdarker:enriched_gloomslate_bricks"));
        assert!(ORELINE_NEW_BLOCK_IDS.contains(&"deeperdarker:gloomslate_light"));
        assert!(ORELINE_NEW_BLOCK_IDS.contains(&"deeperdarker:gloomslate_pot"));
        assert_eq!(ORELINE_SMELTING_RECIPE_IDS.len(), 8);
        assert_eq!(ORELINE_BLASTING_RECIPE_IDS.len(), 8);
        assert_eq!(
            ORELINE_SMELTING_RECIPE_IDS[0],
            "deeperdarker:coal_from_smelting_gloomslate_coal_ore"
        );
        assert_eq!(ORELINE_LIGHT_RECIPE_ID, "deeperdarker:gloomslate_light");
        assert_eq!(
            ORELINE_BLOCKED_RECIPE_TYPES,
            &["deeperdarker:gloomslate_pot_recipe"]
        );
        // Disjoint from slices 1-6 declarations.
        for id in ORELINE_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!DRESSED_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!ECHO_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!BLOOM_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
        }
    }

    #[test]
    fn sculkvariants_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 8): 19 new sculk blockstates
        // (15 variant forms + 4 sculk_stone_*_ore), 15 shaped +
        // 28 stonecutting + 4 smelting + 4 blasting recipes carried,
        // 26 Mekanism compatibility recipes recorded-not-carried.
        assert_eq!(SCULKVAR_NEW_BLOCK_IDS.len(), 19);
        assert!(SCULKVAR_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_stone_brick_stairs"));
        assert!(SCULKVAR_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_stone_coal_ore"));
        assert!(SCULKVAR_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_stone_tile_wall"));
        assert!(SCULKVAR_NEW_BLOCK_IDS.contains(&"deeperdarker:cut_sculk_stone_slab"));
        assert_eq!(SCULKVAR_SHAPED_RECIPE_IDS.len(), 15);
        assert_eq!(SCULKVAR_STONECUTTING_RECIPE_IDS.len(), 28);
        assert_eq!(SCULKVAR_SMELTING_RECIPE_IDS.len(), 4);
        assert_eq!(SCULKVAR_BLASTING_RECIPE_IDS.len(), 4);
        assert_eq!(
            SCULKVAR_BLOCKED_RECIPE_TYPES,
            &["mekanism:crushing", "mekanism:enriching"]
        );
        for id in SCULKVAR_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!DRESSED_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!ORELINE_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
        }
    }

    #[test]
    fn grime_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 9): 5 grime blockstates
        // (`sculk_grime`, `sculk_grime_bricks` plural base, and the
        // singular-brick slab/stairs/wall), 5 shaped + 3 stonecutting
        // recipes for them, plus the 1 smelting leg of the chain
        // (`grime_ball` -> `grime_brick`, both declared since slice 3).
        // 0 compatibility recipes output a grime block in the jar.
        assert_eq!(GRIME_NEW_BLOCK_IDS.len(), 5);
        assert!(GRIME_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_grime"));
        assert!(GRIME_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_grime_bricks"));
        assert!(GRIME_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_grime_brick_stairs"));
        assert!(GRIME_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_grime_brick_slab"));
        assert!(GRIME_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_grime_brick_wall"));
        assert!(!GRIME_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_jaw"));
        assert_eq!(GRIME_SHAPED_RECIPE_IDS.len(), 5);
        assert_eq!(GRIME_STONECUTTING_RECIPE_IDS.len(), 3);
        assert_eq!(GRIME_SMELTING_RECIPE_IDS.len(), 1);
        assert_eq!(GRIME_SMELTING_RECIPE_IDS, &["deeperdarker:grime_brick"]);
        for id in GRIME_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!DRESSED_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!ORELINE_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!SCULKVAR_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
        }
    }

    #[test]
    fn glowingveg_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 10): 6 glowing-vegetation
        // blockstates (`glowing_flowers`, `glowing_grass`,
        // `glowing_roots`, `glowing_roots_plant`, `glowing_vines`,
        // `glowing_vines_plant`), 0 recipes naming any of them in
        // any recipe subtree, and 1 item dropped by the family
        // (`bloom_berries`, from the vines-plant berries loot).
        assert_eq!(GLOWINGVEG_NEW_BLOCK_IDS.len(), 6);
        assert!(GLOWINGVEG_NEW_BLOCK_IDS.contains(&"deeperdarker:glowing_flowers"));
        assert!(GLOWINGVEG_NEW_BLOCK_IDS.contains(&"deeperdarker:glowing_grass"));
        assert!(GLOWINGVEG_NEW_BLOCK_IDS.contains(&"deeperdarker:glowing_roots"));
        assert!(GLOWINGVEG_NEW_BLOCK_IDS.contains(&"deeperdarker:glowing_roots_plant"));
        assert!(GLOWINGVEG_NEW_BLOCK_IDS.contains(&"deeperdarker:glowing_vines"));
        assert!(GLOWINGVEG_NEW_BLOCK_IDS.contains(&"deeperdarker:glowing_vines_plant"));
        assert!(!GLOWINGVEG_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_jaw"));
        assert!(GLOWINGVEG_RECIPE_IDS.is_empty());
        assert_eq!(GLOWINGVEG_NEW_ITEM_IDS, &["deeperdarker:bloom_berries"]);
        assert_eq!(
            GLOWINGVEG_BLOCKED_BEHAVIOURS,
            &["blocked(no-measured-light-level)"]
        );
        for id in GLOWINGVEG_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!DRESSED_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!ORELINE_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!SCULKVAR_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!GRIME_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
        }
    }

    #[test]
    fn liteblocks_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 11): 2 lite blockstates
        // (`lite_block`, `bordered_lite_block`, both cube_all), the
        // standalone `lite` item (DDItems DeferredItem<Item>, item
        // model + lang), and 3 recipes (lite_block 2x2 from lite,
        // shapeless lite_block -> 4 lite, bordered cross). The lite
        // blocks' light levels live only in registration code, so
        // they stay blocked; both blocks are plain vanilla Block
        // registrations with no dedicated class.
        assert_eq!(LITEBLOCKS_NEW_BLOCK_IDS.len(), 2);
        assert!(LITEBLOCKS_NEW_BLOCK_IDS.contains(&"deeperdarker:lite_block"));
        assert!(LITEBLOCKS_NEW_BLOCK_IDS.contains(&"deeperdarker:bordered_lite_block"));
        assert_eq!(LITEBLOCKS_NEW_ITEM_IDS, &["deeperdarker:lite"]);
        assert_eq!(LITEBLOCKS_RECIPE_IDS.len(), 3);
        assert_eq!(
            LITEBLOCKS_BLOCKED_BEHAVIOURS,
            &["blocked(no-measured-light-level)"]
        );
        for id in LITEBLOCKS_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!DRESSED_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!ORELINE_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!SCULKVAR_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!GRIME_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(
                !GLOWINGVEG_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
        }
    }

    #[test]
    fn gloomglass_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 12): 2 blockstates
        // (`gloomy_sculk` silk-touch-only loot, no crafting recipe;
        // `soundproof_glass` survives-explosion loot, 1 shaped jar
        // recipe). Both are plain `DeferredBlock<Block>`
        // registrations; the dedicated GloomySculkBlock class's
        // custom bonemeal spread stays blocked (signatures only).
        assert_eq!(GLOOMGLASS_NEW_BLOCK_IDS.len(), 2);
        assert!(GLOOMGLASS_NEW_BLOCK_IDS.contains(&"deeperdarker:gloomy_sculk"));
        assert!(GLOOMGLASS_NEW_BLOCK_IDS.contains(&"deeperdarker:soundproof_glass"));
        assert!(!GLOOMGLASS_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_jaw"));
        assert_eq!(GLOOMGLASS_RECIPE_IDS, &["deeperdarker:soundproof_glass"]);
        assert_eq!(
            GLOOMGLASS_BLOCKED_BEHAVIOURS,
            &[
                "blocked(no-measured-light-level)",
                "blocked(no-gloomy-sculk-bonemeal-spread)",
                "blocked(pneumaticcraft:heat_properties)",
            ]
        );
        for id in GLOOMGLASS_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!DRESSED_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!ORELINE_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!SCULKVAR_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!GRIME_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(
                !GLOWINGVEG_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
            assert!(
                !LITEBLOCKS_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
        }
    }

    #[test]
    fn grasslily_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 13): 2 blockstates
        // (`gloomy_grass` shears-only loot, no-state cross form;
        // `ice_lily` survives-explosion loot, `has_flower`
        // false/true forms), 0 recipes naming either id in any
        // recipe subtree. Both blocks are dedicated BushBlock
        // subclasses; their light levels live only in registration
        // code, and the custom placement/interaction pieces stay
        // blocked (signatures only, no bytecode bodies read).
        assert_eq!(GRASSLILY_NEW_BLOCK_IDS.len(), 2);
        assert!(GRASSLILY_NEW_BLOCK_IDS.contains(&"deeperdarker:gloomy_grass"));
        assert!(GRASSLILY_NEW_BLOCK_IDS.contains(&"deeperdarker:ice_lily"));
        assert!(!GRASSLILY_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_jaw"));
        assert!(GRASSLILY_RECIPE_IDS.is_empty());
        assert_eq!(
            GRASSLILY_BLOCKED_BEHAVIOURS,
            &[
                "blocked(no-measured-light-level)",
                "blocked(no-gloomy-grass-placement-soil)",
                "blocked(no-ice-lily-placement-soil)",
                "blocked(no-ice-lily-use-item-on)",
                "blocked(no-ice-lily-entity-inside)",
            ]
        );
        for id in GRASSLILY_NEW_BLOCK_IDS {
            assert!(!TEMPLE_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!DRESSED_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!ORELINE_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!SCULKVAR_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(!GRIME_NEW_BLOCK_IDS.contains(id), "{id} double-declared");
            assert!(
                !GLOWINGVEG_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
            assert!(
                !LITEBLOCKS_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
            assert!(
                !GLOOMGLASS_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
        }
    }

    #[test]
    fn cactusflower_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 14): 2 blockstates
        // (`gloomy_cactus` ""-variant, age property from its
        // CactusBlock base, survives-explosion loot;
        // `lily_flower` ""-variant, waterlogged property,
        // survives-explosion loot). Recipes: exactly 1 jar recipe
        // names either id across every recipe subtree — the
        // vanilla-namespace smelting `minecraft:orange_dye`
        // (gloomy_cactus -> orange_dye); lily_flower has none.
        assert_eq!(CACTUSFLOWER_NEW_BLOCK_IDS.len(), 2);
        assert!(CACTUSFLOWER_NEW_BLOCK_IDS.contains(&"deeperdarker:gloomy_cactus"));
        assert!(CACTUSFLOWER_NEW_BLOCK_IDS.contains(&"deeperdarker:lily_flower"));
        assert!(!CACTUSFLOWER_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_jaw"));
        assert_eq!(
            CACTUSFLOWER_RECIPE_IDS,
            &["deeperdarker:orange_dye_from_gloomy_cactus"]
        );
        assert_eq!(
            CACTUSFLOWER_BLOCKED_BEHAVIOURS,
            &[
                "blocked(no-measured-light-level)",
                "blocked(no-gloomy-cactus-placement-soil)",
                "blocked(no-lily-flower-placement-soil)",
                "blocked(no-lily-flower-item-use-on)",
                "blocked(no-measured-lily-flower-effect)",
            ]
        );
        for id in CACTUSFLOWER_NEW_BLOCK_IDS {
            assert!(
                !GRASSLILY_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
            assert!(
                !GLOOMGLASS_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
        }
    }

    #[test]
    fn remaining4_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 15, census-remaining4-0.1.14.log):
        // 3 carried blockstates (`gloomy_geyser` ""-variant,
        // silk-only loot; `infested_sculk` ""-variant, silk-pool loot
        // naming minecraft:sculk; `porous_sculk_gleam` gel_level=0..6
        // variants, survives-explosion loot). Recipes: 0 minecraft
        // crafting recipes name any of the three across every recipe
        // subtree in every namespace; gloomy_geyser's one hit is the
        // pneumaticcraft heat-properties compat entry (recorded-not-
        // carried). `sculk_jaw` (BaseEntityBlock + XP-stealing block
        // entity) stays blocked whole: blocked(no-sculk-jaw-block-entity).
        assert_eq!(REMAINING4_NEW_BLOCK_IDS.len(), 3);
        assert!(REMAINING4_NEW_BLOCK_IDS.contains(&"deeperdarker:gloomy_geyser"));
        assert!(REMAINING4_NEW_BLOCK_IDS.contains(&"deeperdarker:infested_sculk"));
        assert!(REMAINING4_NEW_BLOCK_IDS.contains(&"deeperdarker:porous_sculk_gleam"));
        assert!(!REMAINING4_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_jaw"));
        assert!(REMAINING4_RECIPE_IDS.is_empty());
        assert_eq!(
            REMAINING4_BLOCKED_BEHAVIOURS,
            &[
                "blocked(no-measured-light-level)",
                "blocked(no-geyser-animate-tick)",
                "blocked(no-geyser-step-on)",
                "blocked(pneumaticcraft:heat_properties)",
                "blocked(no-infested-sculk-step-on)",
                "blocked(no-infested-sculk-spawn-after-break)",
                "blocked(no-porous-sculk-gleam-random-tick)",
                "blocked(no-porous-sculk-gleam-use-item-on)",
                "blocked(no-porous-sculk-gleam-analog-output)",
                "blocked(no-sculk-jaw-block-entity)",
            ]
        );
        for id in REMAINING4_NEW_BLOCK_IDS {
            assert!(
                !CACTUSFLOWER_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
            assert!(
                !GRASSLILY_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
            assert!(
                !GLOOMGLASS_NEW_BLOCK_IDS.contains(id),
                "{id} double-declared"
            );
        }
    }

    #[test]
    fn sculkjaw_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured (slice 16, census-sculkdrop-0.1.15.log;
        // v1.4.1 source read in slice 20, clone deleted):
        // 1 blockstate (`biting=false/true` variants on cube_top
        // models); the worldgen ore feature names the full state
        // set {biting=false, can_bite=true}; the constructor's
        // default is {biting=false, can_bite=true} and
        // getCollisionShape is empty while biting (both carried as
        // content). Loot: a single silk-gated self-drop pool with
        // no else pool. Recipes: 0 in every namespace/subtree.
        // Hoe tag: sculk_jaw is the jar list's last member. The BE
        // type + XP store, the entity-inside bite and the
        // scheduled-tick re-arm are native; the step-on/XP-steal/
        // on-remove pieces stay blocked on the pin's write
        // surface.
        assert_eq!(SCULKJAW_NEW_BLOCK_IDS, &["deeperdarker:sculk_jaw"]);
        assert!(SCULKJAW_RECIPE_IDS.is_empty());
        assert_eq!(
            SCULKJAW_BLOCKED_BEHAVIOURS,
            &[
                "blocked(no-measured-light-level)",
                "blocked(no-sculk-jaw-step-on)",
                "blocked(no-sculk-jaw-xp-steal)",
                "blocked(no-player-total-experience-setter)",
                "blocked(no-sculk-jaw-on-remove)",
            ]
        );
        assert!(!REMAINING4_NEW_BLOCK_IDS.contains(&"deeperdarker:sculk_jaw"));
    }

    #[test]
    fn signature_block_is_guaranteed_by_every_start_template() {
        // sculk_gleam occurs only in the four start-pool templates
        // (center_0..3 carry 8, 8, 8, 5) and no degradation rule reads
        // or writes it, so a placed temple shows at least 5.
        assert_eq!(TEMPLE_SIGNATURE_BLOCK, "deeperdarker:sculk_gleam");
        assert_eq!(TEMPLE_SIGNATURE_MIN, 5);
        assert_eq!(TEMPLE_START_GLEAM_COUNTS.iter().min(), Some(&5));
        assert!(
            DEGRADATION_RULES
                .iter()
                .all(|r| r.input_block != TEMPLE_SIGNATURE_BLOCK
                    && r.output_block != TEMPLE_SIGNATURE_BLOCK)
        );
    }

    #[test]
    fn sculxjaw_xp_steal_matches_the_upstream_rule() {
        // Derived from KyaniteMods/DeeperAndDarker v1.4.1
        // (SculkJawBlockEntity.stealXP): level 0 with fewer than 4
        // total points loses all of them, otherwise exactly 4.
        assert_eq!(
            steal_xp(0, 0, 2),
            XpTake {
                taken: 2,
                stored_after: 2
            }
        );
        assert_eq!(
            steal_xp(2, 0, 4),
            XpTake {
                taken: 4,
                stored_after: 6
            }
        );
        assert_eq!(
            steal_xp(3, 5, 100),
            XpTake {
                taken: 4,
                stored_after: 7
            }
        );
        assert_eq!(
            steal_xp(0, 0, 0),
            XpTake {
                taken: 0,
                stored_after: 0
            }
        );
    }

    #[test]
    fn sculxjaw_step_gate_matches_the_upstream_guards() {
        // A plain living player on a can_bite jaw bites; a creative
        // or crouching player and a sculk-tagged monster are skipped;
        // can_bite=false and a non-living entity never bite.
        assert!(step_bites(true, true, true, false, false, false));
        assert!(!step_bites(true, true, true, true, false, false));
        assert!(!step_bites(true, true, true, false, true, false));
        assert!(!step_bites(true, true, false, false, false, true));
        assert!(!step_bites(false, true, true, false, false, false));
        assert!(!step_bites(true, false, false, false, false, false));
    }

    #[test]
    fn sculxjaw_inside_and_tick_rules_match_the_upstream_behaviour() {
        assert!(inside_hurts(true));
        assert!(!inside_hurts(false));
        assert_eq!(clears_biting_on_tick(true), Some(false));
        assert_eq!(clears_biting_on_tick(false), None);
        assert_eq!(
            (SCULKJAW_BITE_DAMAGE, SCULKJAW_BITE_XP, SCULKJAW_BITE_TICKS),
            (3.0, 4, 35)
        );
    }

    #[test]
    fn wardengear_census_matches_the_jar_inventory() {
        // Jar 1.4.1 measured: the gear family ships 18 smithing_transform
        // recipes (9 per material) plus 7 shaped/shapeless crafts, and its
        // two armor materials' defense tables are 4/9/7/4 and 3/8/6/3.
        assert_eq!(GEAR_SMITHING.len(), 18);
        assert_eq!(
            GEAR_SMITHING
                .iter()
                .filter(|g| g.template == "deeperdarker:warden_upgrade_smithing_template")
                .count(),
            9
        );
        assert_eq!(
            smithing_result(
                "deeperdarker:warden_upgrade_smithing_template",
                "minecraft:netherite_chestplate",
                "deeperdarker:reinforced_echo_shard"
            ),
            Some("deeperdarker:warden_chestplate")
        );
        assert_eq!(
            smithing_result(
                "deeperdarker:resonarium_upgrade_smithing_template",
                "minecraft:diamond_chestplate",
                "deeperdarker:resonarium_plate"
            ),
            Some("deeperdarker:resonarium_chestplate")
        );
        assert_eq!(
            smithing_result(
                "deeperdarker:warden_upgrade_smithing_template",
                "minecraft:diamond_chestplate",
                "deeperdarker:reinforced_echo_shard"
            ),
            None
        );
        assert_eq!(armor_points("deeperdarker:warden_chestplate"), Some(9));
        assert_eq!(armor_points("deeperdarker:resonarium_chestplate"), Some(8));
        assert_eq!(armor_points("deeperdarker:warden_leggings"), Some(7));
        assert_eq!(armor_points("deeperdarker:resonarium_helmet"), Some(3));
        assert_eq!(armor_points("deeperdarker:warden_sword"), None);
        assert_eq!(armor_toughness("deeperdarker:warden_chestplate"), Some(4.0));
        assert_eq!(
            armor_toughness("deeperdarker:resonarium_chestplate"),
            Some(2.0)
        );
        let warden: u32 = ["helmet", "chestplate", "leggings", "boots"]
            .iter()
            .filter_map(|piece| armor_points(&format!("deeperdarker:warden_{piece}")))
            .sum();
        assert_eq!(warden, 24);
        let resonarium: u32 = ["helmet", "chestplate", "leggings", "boots"]
            .iter()
            .filter_map(|piece| armor_points(&format!("deeperdarker:resonarium_{piece}")))
            .sum();
        assert_eq!(resonarium, 20);
    }
}
