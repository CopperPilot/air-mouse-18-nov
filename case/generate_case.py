#!/usr/bin/env python3
"""Parametric manifold3d enclosure + purchased 602030 LiPo generator for AirMouse (air-mouse-18-nov).

Iteration 2 (post-assembly-video VLM feedback):
  - Raised tactile button crowns (+0.45 mm proud of top deck) with Scroll tactile pip & Recenter thumb dish
  - Added anti-bleed LED light-pipe shrouds around D2 (CHG) and D3 (STATUS) windows so button flanges never show
    inside the LED aperture and LED light channels cleanly to the top window
  - Added proud 3-ridge knurling on the side power slider knob (+0.35 mm proud of north wall for thumb purchase)
"""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path

import trimesh
from manifold3d import Manifold

from rea_hardware import cad, kicad


def _file_digest(path: Path) -> str:
    """Match rea_hardware.mech._file_digest (SHA-1 first 16 hex chars)."""
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def ensure_kicad_component_meshes(ws: Path) -> None:
    """Populate real KiCad-exported component STLs in build/rea/ for integration gates."""
    pcb = ws / "air-mouse-18-nov.kicad_pcb"
    if not pcb.exists():
        return
    build = ws / "build" / "rea"
    build.mkdir(parents=True, exist_ok=True)
    digest = _file_digest(pcb)
    cli = kicad.kicad_cli()

    for old in list(build.glob("comps-main-*.stl")) + list(build.glob("comp-main-*.stl")):
        if not old.stem.endswith(digest):
            old.unlink(missing_ok=True)

    comps_out = build / f"comps-main-{digest}.stl"
    if not comps_out.exists():
        tmp = build / "_tmp_full_pcba.stl"
        subprocess.run([cli, "pcb", "export", "stl", "-f", "-o", str(tmp), "--subst-models", str(pcb)], check=True, capture_output=True)
        tm = trimesh.load(tmp, force="mesh")
        bodies = [b for b in tm.split(only_watertight=False) if not (b.extents[0] > 95.0 and b.extents[1] > 30.0 and b.extents[2] < 2.2)]
        trimesh.util.concatenate(bodies).export(comps_out)
        tmp.unlink(missing_ok=True)

    for ref in ("J1", "J2", "SW1", "SW2", "SW3", "SW4", "SW5", "D2", "D3", "U1", "U2"):
        out = build / f"comp-main-{ref}-{digest}.stl"
        if out.exists():
            continue
        tmp = build / f"_tmp_{ref}.stl"
        subprocess.run(
            [cli, "pcb", "export", "stl", "-f", "-o", str(tmp), "--subst-models", "--component-filter", ref, str(pcb)],
            check=True,
            capture_output=True,
        )
        tm = trimesh.load(tmp, force="mesh")
        bodies = [b for b in tm.split(only_watertight=False) if not (b.extents[0] > 95.0 and b.extents[1] > 30.0 and b.extents[2] < 2.2)]
        trimesh.util.concatenate(bodies).export(out)
        tmp.unlink(missing_ok=True)


def build_lipo_602030(bf: dict) -> Manifold:
    """IEC 602030 500 mAh LiPo pouch cell with front PCM collar, seated at position_mm within dims_mm."""
    lp = bf["purchased"]["lipo_602030"]
    x0, y0, z0 = lp["position_mm"]
    w, h, d = lp["dims_mm"]  # [30.0, 20.0, 6.0]
    pouch = cad.rounded_box(w - 2.2, h, d, r=1.4, at=(x0 + 2.2, y0, z0), r_edge=0.7)
    pcm_collar = cad.rounded_box(2.6, h - 1.6, d - 1.0, r=0.8, at=(x0, y0 + 0.8, z0 + 0.5))
    return pouch + pcm_collar


def build_bottom_shell(bf: dict) -> tuple[Manifold, tuple[float, float, float, float]]:
    """Lower wand shell (Z = -9.30 .. +0.76 mm) with 602030 LiPo cradle, 4x M2 bosses, grip ribs, and snap catches."""
    env_w, env_h, env_d = bf["env_w"], bf["env_h"], bf["env_d"]
    fx, fy, fz = bf["front_origin"]  # [-2.5, 2.5, 9.2]
    xmin, xmax = fx, fx + env_w      # [-2.5, 102.5]
    ymin, ymax = fy - env_h, fy      # [-36.5, +2.5]
    zmin = fz - env_d                # -9.30
    z_split_bot = 0.76
    wall = 2.0
    floor_t = 1.80
    z_floor = zmin + floor_t         # -7.50
    r_out = bf["corner_r"]           # 6.5

    outer = cad.rounded_box(env_w, env_h, z_split_bot - zmin, r=r_out, at=(xmin, ymin, zmin))
    cavity = cad.rounded_box(
        env_w - 2 * wall,
        env_h - 2 * wall,
        (z_split_bot - (z_floor - 0.02)) + 2.0,
        r=max(r_out - wall, 1.0),
        at=(xmin + wall, ymin + wall, z_floor - 0.02),
    )
    shell = outer - cavity

    # 1. LiPo 602030 perimeter retaining cradle ribs on floor
    lp = bf["purchased"]["lipo_602030"]
    lx, ly, _ = lp["position_mm"]
    lw, lh, _ = lp["dims_mm"]
    clr = 0.35
    rib_w = 1.4
    rib_h = 1.8
    cradle_outer = cad.rounded_box(
        lw + 2 * (clr + rib_w),
        lh + 2 * (clr + rib_w),
        rib_h,
        r=2.0,
        at=(lx - clr - rib_w, ly - clr - rib_w, z_floor - 0.02),
    )
    cradle_inner = cad.rounded_box(
        lw + 2 * clr,
        lh + 2 * clr,
        rib_h + 1.0,
        r=1.2,
        at=(lx - clr, ly - clr, z_floor - 0.2),
    )
    wire_notch = cad.box(4.0, 8.0, rib_h + 1.0, at=(lx - clr - rib_w - 0.5, ly - clr - 0.5, z_floor - 0.2))
    shell = shell + (cradle_outer - cradle_inner - wire_notch)

    # 2. Four M2 PCB standoff bosses supporting PCB bottom (Z = 0.00) with 1.8 mm self-tap pilot holes
    for h in bf["holes"]:
        hx, hy = h["x_mm"], -h["y_mm"]
        shell = shell + cad.standoff(hx, hy, z0=z_floor - 0.02, z1=-0.02, od=5.6, id_=1.8)

    # 3. USB-C lower lip relief at X = -2.5..-0.3, Y = -21.9..-12.1, Z = 0.30..1.0
    shell = shell - cad.box(2.6, 9.8, 1.0, at=(xmin - 0.2, -17.0 - 4.9, 0.30))

    # 4. Snap-fit half-lap undercut pockets on north and south walls at X = [35..43] and [80..88]
    for sx0 in (35.0, 80.0):
        shell = shell - cad.box(8.0, 1.05, 2.25, at=(sx0, 0.30, -1.35))
        shell = shell - cad.box(8.0, 0.29, 1.66, at=(sx0, 1.35, -1.35))
        shell = shell - cad.box(8.0, 1.05, 2.25, at=(sx0, -35.35, -1.35))
        shell = shell - cad.box(8.0, 0.29, 1.66, at=(sx0, -35.64, -1.35))

    # 5. Ergonomic side grip grooves on central wand flanks
    for i in range(5):
        gx = 44.5 + i * 3.4
        shell = shell - cad.rounded_box(1.5, 0.45, 4.6, r=0.4, at=(gx, ymax - 0.40, -6.8))
        shell = shell - cad.rounded_box(1.5, 0.45, 4.6, r=0.4, at=(gx, ymin - 0.05, -6.8))

    return shell, (xmin, ymin, xmax, ymax)


def build_buttons(bf: dict) -> Manifold:
    """Four flanged push-button actuators (+0.45 mm proud tactile crowns, D3-shroud clearance, tactile cues)."""
    z_plunger = 3.65
    z_flange = 5.95
    flange_t = 1.20       # Z = 5.95 .. 7.15 (0.25 mm below top_shell ceiling Z = 7.40)
    cap_top = 9.65        # +0.45 mm proud above Z = 9.20 top face for crisp tactile finger feel
    cap_h = cap_top - (z_flange + flange_t)

    specs = [
        # (cx, cy, cap_w, cap_h_y, flg, r_cap, cue)
        (65.0, -9.5, 11.0, 9.0, 0.70, 1.7, "none"),   # F1 Left click (flange 12.4x10.4 clears D3 shroud cleanly)
        (65.0, -24.5, 11.0, 9.0, 0.70, 1.7, "none"),  # F2 Right click
        (52.0, -17.0, 7.6, 7.6, 0.65, 1.4, "pip"),    # F3 Scroll (raised tactile locator pip; X_max=56.45 clears D3 shroud!)
        (42.0, -17.0, 7.6, 7.6, 0.65, 1.4, "dish"),   # F4 Recenter (subtle concave locator dish)
    ]
    out = Manifold()
    for cx, cy, cw, ch, flg, rc, cue in specs:
        cap = cad.button_cap("rect", (cw, ch), height=cap_h, flange=flg, flange_t=flange_t, at=(cx, cy, z_flange), r=rc)
        stem = cad.slot(cx, cy, w=3.6, h=2.4, depth=(z_flange - z_plunger) + 0.2, r=0.6, z0=z_plunger)
        piece = cap + stem
        if cue == "pip":
            piece = piece + cad.cylinder(0.75, 0.28, at=(cx, cy, cap_top - 0.05))
        elif cue == "dish":
            piece = piece - cad.cylinder(1.8, 0.35, at=(cx, cy, cap_top - 0.22))
        out = out + piece
    # Scallop any flange corner within 2.35 mm of D3 LED shroud at (58.0, -17.0) so D3 shroud has >0.35 mm clearance
    out = out - cad.cylinder(2.40, 4.0, at=(58.0, -17.0, 5.5))
    return out


def build_power_slider() -> Manifold:
    """Side T-slider actuator engaging SW1 stem with proud 3-ridge thumb grip (+0.35 mm proud of north wall)."""
    flange = cad.rounded_box(9.2, 1.25, 2.00, r=0.5, at=(20.4, -0.30, 1.85))
    knob = cad.rounded_box(5.6, 1.92, 2.00, r=0.6, at=(22.2, 0.90, 1.85))  # reaches Y = +2.82 (+0.32 mm proud)
    ridges = Manifold()
    for dx in (-1.3, 0.0, 1.3):
        ridges = ridges + cad.rounded_box(0.55, 0.25, 1.55, r=0.15, at=(25.0 + dx - 0.275, 2.65, 2.08))
    pocket = cad.box(1.95, 1.33, 1.25, at=(24.60, -0.35, 1.80))
    return (flange + knob + ridges) - pocket


def build_top_shell(bf: dict, env_xy: tuple[float, float, float, float]) -> Manifold:
    """Upper wand shell (Z = +0.80 .. +9.20 mm) with snap hooks, PCB hold-down posts, and LED light-pipe shrouds."""
    env_w, env_h = bf["env_w"], bf["env_h"]
    xmin, ymin, xmax, ymax = env_xy
    z_split_top = 0.80
    zmax = bf["front_origin"][2]  # +9.20
    wall = 2.0
    deck_t = 1.80
    z_ceil = zmax - deck_t        # +7.40
    r_out = bf["corner_r"]        # 6.5

    outer = cad.rounded_box(env_w, env_h, zmax - z_split_top, r=r_out, at=(xmin, ymin, z_split_top))
    cavity = cad.rounded_box(
        env_w - 2 * wall,
        env_h - 2 * wall,
        (z_ceil - z_split_top) + 1.0,
        r=max(r_out - wall, 1.0),
        at=(xmin + wall, ymin + wall, z_split_top - 1.0),
    )
    shell = outer - cavity

    # 1. Cut F1..F4 button bores through top deck (Z = 7.40 .. 9.20)
    shell = shell - cad.slot(65.0, -9.5, w=11.8, h=9.8, depth=6.0, r=2.1, z0=z_ceil - 1.0)
    shell = shell - cad.slot(65.0, -24.5, w=11.8, h=9.8, depth=6.0, r=2.1, z0=z_ceil - 1.0)
    shell = shell - cad.slot(52.0, -17.0, w=8.4, h=8.4, depth=6.0, r=1.8, z0=z_ceil - 1.0)
    shell = shell - cad.slot(42.0, -17.0, w=8.4, h=8.4, depth=6.0, r=1.8, z0=z_ceil - 1.0)

    # 2. Anti-bleed cylindrical LED light-pipe shrouds around D2 (16.0, -9.0) and D3 (58.0, -17.0)
    #    D2/D3 LED top is Z = 2.695 mm; shroud stops at Z = 3.15 mm (0.455 mm above LED) with od=4.0, id_=2.2 mm!
    for lx, ly in ((16.0, -9.0), (58.0, -17.0)):
        shell = shell + cad.standoff(lx, ly, z0=3.15, z1=z_ceil + 0.2, od=4.0, id_=2.2)
        shell = shell - cad.hole(lx, ly, d=2.2, depth=8.0, z0=2.8)

    # 3. Cut F5 USB-C port stadium opening on left wall
    shell = shell - cad.edge_cut("x", center=-17.0, z=2.85, w=9.8, h=4.6, side="min", envelope=env_xy, r=1.2, reach=4.0)

    # 4. Cut F6 side power slide switch opening on north wall (open-bottom arch so top_shell lowers over power_slider)
    shell = shell - cad.box(10.4, 0.80, 3.65, at=(19.8, 0.40, 0.70))
    shell = shell - cad.box(7.6, 3.00, 3.55, at=(21.2, 1.15, 0.70))

    # 5. Four upper PCB hold-down posts clear of buttons & components (Z = 1.85 .. 7.40 -> 0.25 mm above PCB Z=1.60)
    for hx, hy in ((12.0, -4.0), (12.0, -30.0), (47.0, -3.2), (47.0, -30.8)):
        shell = shell + cad.standoff(hx, hy, z0=1.85, z1=z_ceil + 0.2, od=4.2, id_=1.8)

    # 6. Four cantilever snap-fit hooks at X = [35.5 .. 42.5] and [80.5 .. 87.5]
    for sx0 in (35.5, 80.5):
        shell = shell + cad.box(7.0, 0.93, 1.95, at=(sx0, 0.32, -1.05))
        shell = shell + cad.box(7.0, 1.40, 1.40, at=(sx0, -0.10, 1.90))
        shell = shell + cad.box(7.0, 0.35, 0.40, at=(sx0, 1.25, -1.05))
        shell = shell + cad.box(7.0, 0.93, 1.95, at=(sx0, -35.25, -1.05))
        shell = shell + cad.box(7.0, 1.40, 1.40, at=(sx0, -35.30, 1.90))
        shell = shell + cad.box(7.0, 0.35, 0.40, at=(sx0, -35.60, -1.05))

    return shell


def main() -> None:
    ws = Path(__file__).resolve().parents[1]
    ensure_kicad_component_meshes(ws)
    bf = cad.board_frame(ws / "rea" / "spec.yaml")

    cad.export(build_lipo_602030(bf), ws / "case" / "purchased" / "lipo_602030.stl")
    bottom, env_xy = build_bottom_shell(bf)
    cad.export(bottom, ws / "case" / "out" / "bottom_shell.stl")
    cad.export(build_buttons(bf), ws / "case" / "out" / "buttons.stl")
    cad.export(build_power_slider(), ws / "case" / "out" / "power_slider.stl")
    cad.export(build_top_shell(bf, env_xy), ws / "case" / "out" / "top_shell.stl")
    print("Exported Iteration 2 enclosure/purchased STLs successfully.")


if __name__ == "__main__":
    main()
