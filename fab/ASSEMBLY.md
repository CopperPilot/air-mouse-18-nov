# Wireless Handheld AirMouse: manufacturing and assembly

Generated from `rea/spec.yaml` and the board package; the collision, retention and cable gates check the same steps. Directions are in the product frame (+Z is up through the board's top side).

## 1. Boards (fab house: PCB + assembly)

- Fab profile `lioncircuits`: 2 layers, 1.6 mm, assembled on top.
- Soldered parts: 46 placements on top, 0 on the bottom (`fab/air-mouse-18-nov-cpl.csv`).
- Files:
  - `fab/air-mouse-18-nov-gerbers.zip`
  - `fab/air-mouse-18-nov-cpl.csv`
  - `fab/air-mouse-18-nov-bom.csv`
  - `fab/air-mouse-18-nov-bom-lioncircuits.csv`
  - `fab/air-mouse-18-nov-pos-top.csv`
  - `fab/air-mouse-18-nov-pos-bottom.csv`
  - `fab/air-mouse-18-nov-pos.zip`
  - `fab/air-mouse-18-nov.step`
  - `fab/air-mouse-18-nov-schematic.pdf`

## 2. Bought parts fitted after soldering

| Part | MPN | What it is | Where it goes |
|---|---|---|---|
| lipo_602030 | - | 500 mAh 3.7 V 1S 602030 LiPo Pouch Battery with PCM and 2-Pin JST-PH 2.0 mm Plug | - |

## 3. Final assembly, in order

1. **bottom_shell (fdm)**. The base the rest is built on.
2. **lipo_602030 (500 mAh 3.7 V 1S 602030 LiPo Pouch Battery with PCM and 2-Pin JST-PH 2.0 mm Plug)**: insert along -Z (24 mm travel). Bonded with bottom_shell.
   602030 LiPo seated on PSA pad inside lower cradle
3. **the assembled board (PCBA)**: insert along -Z (28 mm travel). Held captive by a part fitted later with bottom_shell, top_shell.
   PCBA lowers onto 4x M2 bosses and locating pins, trapped from above by top_shell ribs
4. **power_slider (fdm)**: insert along -Y (18 mm travel). Held captive by a part fitted later with bottom_shell, top_shell.
   Side slider cap drops onto SW1 stem in side channel prior to top_shell closure
5. **buttons (fdm)**: insert along -Z (26 mm travel). Held captive by a part fitted later with top_shell.
   Flanged button caps rest above SW2..SW5 plungers and are captured by top_shell openings
6. **top_shell (fdm)**: insert along -Z (32 mm travel). Snaps in with bottom_shell.
   Upper shell snaps onto bottom_shell via 4 cantilever barbs

## 4. Enclosure parts

| Part | Qty | Process | Material | File |
|---|---|---|---|---|
| bottom_shell | 1 | fdm | PETG | `fab/mech/bottom_shell.stl` |
| buttons | 1 | fdm | PETG | `fab/mech/buttons.stl` |
| power_slider | 1 | fdm | PETG | `fab/mech/power_slider.stl` |
| top_shell | 1 | fdm | PETG | `fab/mech/top_shell.stl` |
