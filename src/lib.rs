//! Deeper and Darker for Horizon — Otherside portal formation.
//!
//! Slice 1: the gloomslate stone line and recipes are carried content
//! (declarations under `data/deeperdarker/horizon/`); this crate owns the
//! one native rule — using a Heart of the Deep on a reinforced-deepslate
//! frame fills it with `otherside_portal` blocks. The frame geometry
//! lives in [`runtime`] and is unit-tested without the game.
//!
//! Slice 20 adds the sculk jaw's block entity and in-block behaviour, derived
//! from the upstream v1.4.1 source: the saved `experience` store, the
//! entity-inside bite and the scheduled-tick re-arm. What this pin cannot
//! express is recorded per piece in `notes.md`.
use std::sync::Arc;

use mod_api::{
    self, BlockClick, BlockEntityEvent, BlockEntityPart, BlockMetadata, BlockPart, BlockState,
    BlockUpdateFlags, Compound, EntityInsideEvent, EntityWrite, Flow, Hand, Hooks, HostBlockStates,
    HostSide, InsideEffect, InteractionResult, LevelRandomHost, LevelRef, LevelSide,
    LevelWriteHost, Registrar, RegistrationContext, ServerHost, Tag, TickBlockEvent,
    UseItemOnBlockEvent, UsePhase,
};

pub mod runtime;

use runtime::{Cell, PortalGeom, find_portal, is_heart};

/// The sculk jaw block, declared as content; this crate owns its block entity
/// and its in-block behaviour.
const SCULK_JAW: &str = "deeperdarker:sculk_jaw";

/// The sculk jaw's block entity and block behaviour (slice 20), derived from
/// the upstream v1.4.1 `SculkJawBlock` / `SculkJawBlockEntity`: the saved
/// `experience` store, the entity-inside bite and the scheduled-tick re-arm.
/// The step-on bite and the XP steal are blocked at this pin (the
/// `block_step_on` hook has no host, `entity_inside` gets no player handle,
/// and nothing writes a player's total experience) and are recorded in
/// `notes.md`.
struct SculkJaw;

#[mod_api::horizon_part]
impl BlockPart for SculkJaw {
    /// `SculkJawBlock.entityInside`: every living entity inside is hurt for 3.
    /// The jar steals 4 XP from a player in the same call; that half has no
    /// player handle on the level random host (recorded blocked).
    fn entity_inside(&self, level: &mut dyn LevelRandomHost, event: &mut EntityInsideEvent<'_>) {
        let living = level.swept_entity().is_some_and(|swept| swept.living);
        if !runtime::inside_hurts(living) {
            return;
        }
        event.effects.run_after(
            InsideEffect::Freeze,
            EntityWrite::Hurt {
                source: None,
                amount: runtime::SCULKJAW_BITE_DAMAGE,
            },
        );
    }

    /// `SculkJawBlock.tick`: the scheduled tick a bite sets 35 ticks later
    /// clears `biting`.
    fn tick_block(&self, level: &mut dyn LevelWriteHost, event: &mut TickBlockEvent) -> Flow {
        let pos = [event.pos.x, event.pos.y, event.pos.z];
        let biting = level.state_property(event.state, "biting") == Some("true");
        if let Some(next) = runtime::clears_biting_on_tick(biting) {
            let value = if next { "true" } else { "false" };
            level.set_block_property(
                pos,
                "biting",
                value,
                BlockUpdateFlags::NEIGHBORS.bits() | BlockUpdateFlags::CLIENTS.bits(),
            );
        }
        Flow::Continue
    }
}

#[mod_api::horizon_part]
impl BlockEntityPart for SculkJaw {
    /// `SculkJawBlock.newBlockEntity`: the jaw's saved `experience` starts at 0
    /// (`SculkJawBlockEntity.loadAdditional` reads it back).
    fn block_entity(
        &self,
        _level: LevelSide,
        event: &mut BlockEntityEvent<'_>,
    ) -> Option<Compound> {
        (event.block == SCULK_JAW).then(jaw_initial_data)
    }
}

/// The jaw block entity's initial saved data: the upstream `experience` field.
fn jaw_initial_data() -> Compound {
    let mut data = Compound::new();
    data.insert("experience".into(), Tag::Int(0));
    data
}

#[derive(Default)]
struct Mod;

#[mod_api::horizon_mod]
impl Hooks for Mod {
    /// Declare the sculk jaw block entity type and attach its Part.
    fn register(&self, r: &mut dyn Registrar, _cx: &RegistrationContext) {
        let kind = r.declare_block_entity_type("sculk_jaw", vec![SCULK_JAW.to_owned()]);
        if let Err(error) = r.attach_block_entity_part(&kind, "sculk_jaw", Arc::new(SculkJaw)) {
            eprintln!("Deeper and Darker: the sculk jaw block-entity part was refused: {error}");
        }
    }

    /// `WardenHeartItem.useOn`: a Heart of the Deep clicked against a
    /// block tries to spawn the portal in the empty interior cell on the
    /// clicked face. On success the heart is consumed (survival) and the
    /// click is claimed; on failure nothing happens.
    fn use_item_on_block(&self, host: HostSide<'_>, event: &mut UseItemOnBlockEvent<'_>) -> Flow {
        if event.phase != UsePhase::ItemBeforeBlock {
            return Flow::Continue;
        }
        let HostSide::Server(host) = host else {
            return Flow::Continue;
        };
        let click = event.click;
        let Some(stack) = click.stack else {
            return Flow::Continue;
        };
        if !is_heart(&stack.item().id(&*host)) {
            // Slices 4-5: an axe strips an echo log/wood or a blooming
            // stem into its stripped form (the pin has no content strip
            // mapping for mod blocks). The heart branch keeps priority.
            if runtime::is_axe(&stack.item().id(&*host)) && strip_wood_block(host, click) {
                *event.cancellation_result = InteractionResult::SuccessServer;
                return Flow::Cancel;
            }
            return Flow::Continue;
        }
        // Upstream only forms portals in the Overworld and the Otherside;
        // this slice has no Otherside level, so the Overworld is the
        // expressible half.
        if click.dimension.key().id() != "minecraft:overworld" {
            return Flow::Continue;
        }
        let Some(level) = host.level(click.dimension.key().id()) else {
            return Flow::Continue;
        };
        let face = click.hit.face;
        let at = [
            click.pos[0] + face[0],
            click.pos[1] + face[1],
            click.pos[2] + face[2],
        ];
        let classify = |pos: [i32; 3]| -> Cell {
            let Some(state) = level.block_state(&*host, pos) else {
                return Cell::Other;
            };
            let facts: &dyn mod_api::Host = &*host;
            let states = facts.block_states();
            match states.name(state.block()) {
                Ok(name) if name == runtime::FRAME_BLOCK => Cell::Frame,
                Ok(name) if name == "minecraft:air" || name == "minecraft:cave_air" => Cell::Empty,
                _ => Cell::Other,
            }
        };
        let Some(geom) = find_portal(at, &classify) else {
            return Flow::Continue;
        };
        if !fill_portal(host, level, &geom) {
            return Flow::Continue;
        }
        // Survival consumption, as upstream (`setItemInHand(EMPTY)` for a
        // stack of one — the heart stacks to 1).
        let creative = host
            .player(click.player)
            .and_then(|player| player.is_creative(&*host))
            .unwrap_or(false);
        if !creative
            && let Some(player) = host.player(click.player)
            && let Some(living) = host.living(player.entity())
        {
            consume_one(host, living, click.hand, click.stack);
        }
        *event.cancellation_result = InteractionResult::SuccessServer;
        Flow::Cancel
    }
}

/// Place `otherside_portal[axis=...]` in every interior cell of `geom`.
fn fill_portal(host: &mut dyn ServerHost, level: LevelRef, geom: &PortalGeom) -> bool {
    let Some(block) = host.block_key(runtime::PORTAL_BLOCK) else {
        return false;
    };
    let Some(default) = host.block_state_default(block) else {
        return false;
    };
    let facts: &dyn mod_api::Host = &*host;
    let states = facts.block_states();
    let Ok(state) = default.with(&states, "axis", geom.axis.property()) else {
        return false;
    };
    let mut placed = true;
    for pos in geom.cells() {
        if level.set_block(host, pos, state, update_flags()).is_err() {
            placed = false;
        }
    }
    placed
}

/// Axe strip (slices 4-5): replace the clicked echo log/wood or
/// blooming stem block with its stripped form, preserving `axis`
/// where the template carries one (the stem's pipe properties reset
/// to the stripped form's defaults). Returns `false` when the clicked
/// block is not strippable. Deviation from vanilla axe use: no tool
/// wear or sound is applied (the hook replaces the block and claims
/// the click before the vanilla axe action runs).
fn strip_wood_block(host: &mut dyn ServerHost, click: &BlockClick<'_>) -> bool {
    let Some(level) = host.level(click.dimension.key().id()) else {
        return false;
    };
    let Some(state) = level.block_state(&*host, click.pos) else {
        return false;
    };
    let facts: &dyn mod_api::Host = &*host;
    let states = facts.block_states();
    let Ok(name) = states.name(state.block()) else {
        return false;
    };
    let Some(target) = runtime::strip_target(name) else {
        return false;
    };
    let Some(block) = host.block_key(target) else {
        return false;
    };
    let Some(default) = host.block_state_default(block) else {
        return false;
    };
    let stripped = match state.property(&states, "axis") {
        Ok(Some(axis)) => default.with(&states, "axis", axis).unwrap_or(default),
        _ => default,
    };
    level
        .set_block(host, click.pos, stripped, update_flags())
        .is_ok()
}

/// Block-update flags for a portal fill (notify neighbours, no re-render
/// semantics beyond the game's normal sync).
fn update_flags() -> BlockUpdateFlags {
    BlockUpdateFlags::NEIGHBORS | BlockUpdateFlags::CLIENTS
}

/// Take one of `stack` from `hand`; an emptied hand becomes empty.
fn consume_one(
    host: &mut dyn ServerHost,
    living: mod_api::LivingRef,
    hand: Hand,
    stack: Option<&mod_api::ItemStack>,
) {
    let Some(stack) = stack else {
        return;
    };
    let left = stack.count().saturating_sub(1);
    let held = if left == 0 {
        None
    } else {
        let mut held = stack.clone();
        if held.set_count(left).is_err() {
            return;
        }
        Some(held)
    };
    let _ = living.set_hand_item(host, hand, held);
}

/// The block state at `pos` as a string id, for tests and debugging glue.
#[allow(dead_code)]
fn state_id(host: &dyn ServerHost, state: BlockState) -> String {
    host.block_state_string(state).unwrap_or_default()
}
