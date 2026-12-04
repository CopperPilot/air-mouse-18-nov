# DFM Check, Fixes & Lion Circuits Upload Summary (`air-mouse-18-nov`)

## 1. JLCPCB DFM Verification (`jlcdfm.com`)
- **Initial Run (`pcbUploadFileId=651281208115331073`)**: `0` dangers, `33` warnings (`16` PTH without pad on `NPTH.drl`, `13` Silkscreen to pad, `4` Via placed within a pad).
- **KiCad DRC (`air-mouse-18-nov.kicad_pcb`)**: `0` errors, `0` unconnected items, `0` schematic parity errors; `1` `silk_edge_clearance` (`SW1`), `1` `silk_overlap` (`SW6`/`SW7`).

### Fixes Applied
1. **Via Placed Within a Pad (`4 -> 0`)**: Removed the 4 open `thru_hole` thermal vias inside `U1` (`ESP32-S3-WROOM-1`) pad `41` and added 4 `GND` stitching vias (`0.75 mm` pad / `0.40 mm` drill) just outside the `3.9 x 3.9 mm` thermal pad at `(81.8, 14.5)`, `(81.8, 16.5)`, `(87.8, 14.5)`, and `(87.8, 16.5)` connected via `0.5 mm` `F.Cu` traces.
2. **Silkscreen to Pad (`13 -> 0`)**:
   - Shifted pin-1 `F.SilkS` triangles outward by `0.15 mm` on `U2`, `U4`, `U5`, and `Q1`.
   - Trimmed `J2` `F.SilkS` lines to `>= 0.30 mm` clearance and moved `J2` Reference text clear of `R6`.
   - Adjusted `SW7` `F.SilkS` lines (`y = ±1.74`, shortened around via `(72.58, 14.485)`) and moved `SW7` Reference text clear of `SW6`.
   - Moved `U1` Reference text clear of the new `GND` via at `(81.8, 16.5)`.
3. **KiCad DRC Silkscreen (`2 -> 0`)**: Moved `SW1` top silkscreen line inward (`y = 2.05` local, `0.30 mm` inside `Edge.Cuts`) and resolved `SW6`/`SW7` Reference overlap.
4. **Final JLCPCB DFM Run (`pcbUploadFileId=651627294793269250`)**:
   - **Dangers**: `0` (resolved the `2` `Via to pad` dangers at `U5` pad `2` and `U3` pad `2` by relocating those `GND` stitching vias to `(9.35, 17.20)` and `(14.10, 19.55)` and nudging `/USB_DP` and `VBUS` for `>= 0.22 mm` clearance).
   - **Via placed within a pad**: `0` warnings (down from `2`).
   - **Silkscreen to pad / hole**: `0` dangers, `0` warnings.
   - **Pth without pad**: `16` warnings — verified via `dfm-details` that all `16` are the `8` intentional `np_thru_hole` mechanical/alignment holes (`J1` x2, `SW1` x2, `H1..H4` x4, counted across 2 outer copper layers) because JLCDFM's automatic drill parser classifies Excellon `.drl` files as `Plated drill layers`. All other `32` DFM checks report `0` dangers and `0` warnings.

## 2. Lion Circuits Upload (`PID 260838`)
- **Project**: `air-mouse-18-nov-dfm-final` (`PID 260838`, `https://order.lioncircuits.com/projectdetails/260838/quotation?step=summary`)
- **Files Uploaded**: `fab/air-mouse-18-nov-gerbers.zip` (`100.00 x 34.00 mm`, 2-layer, DFM-clean Dec 4 build), `fab/air-mouse-18-nov-lc-bom.csv` (`20` lines / `46` parts), `fab/air-mouse-18-nov-cpl.csv` (`46` top-side placements).
- **BOM & Quote Status**: `20/20` lines matched in stock (`0` needs review, `0` out of stock). Subtotal `₹15,777.29` (PCB fab `₹1,027.00` + PCBA `₹7,180.00` + Components `₹7,570.29`, Standard shipping `₹0.00`, GST 18% `₹2,839.65`, Total `₹18,617.00` for 5 PCBs / 5 PCBAs; estimated dispatch `28 Dec`). Saved to cart; payment left to user.

## 3. Workspace Cleanup
- Removed stale pre-DFM-fix 2x1 panel outputs (`fab/panel/`, `fab/air-mouse-18-nov-panel-gerbers.zip`, `fab/air-mouse-18-nov-panel-cpl.csv`, `fab/air-mouse-18-nov-panel-lc-bom.csv`), redundant pos exports (`fab/air-mouse-18-nov-pos-top.csv`, `fab/air-mouse-18-nov-pos-bottom.csv`, `fab/air-mouse-18-nov-pos.zip`), superseded notes (`fab-readiness-lioncircuits.md`, `jlcpcb-dfm-clear-run.md`), and `.history/`.
- Synced `fab/gerbers/` with the final `fab/air-mouse-18-nov-gerbers.zip`.
