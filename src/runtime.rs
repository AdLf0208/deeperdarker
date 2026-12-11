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
}
