# PCB Layout & LionCircuits Flash DFM Audit (`air-mouse-18-nov`)

## 1. Fabricator & Assembly Tier Contract
- **Fabricator & Assembler**: LionCircuits (`order.lioncircuits.com`, India)
- **Target Tier**: **Flash (`1-2 Days` / `2-3 Days`)** + Rush + Custom + MII 2-Layer Turnkey PCBA
- **Stackup & Finish**: 2-Layer FR4 (`1.6 mm`, `1 oz` outer Cu, **ENIG** finish for LGA-14 `LSM6DSLTR` & 16-pin USB-C coplanarity, Top-side SMT only)
- **Panelization**: `100.0 x 34.0 mm` (R4.0 corners) single wand -> **2x1 mouse-bite panel (`100.0 x 87.0 mm`)** exceeding LionCircuits' `100 x 50 mm` automated SMT minimum.

## 2. Capability vs. Actual Routed Geometry Audit

| Parameter | LionCircuits Flash Limit | Design Rule Set | Actual Routed Board | Status |
|---|---|---|---|---|
| Copper Layers | 2 | 2 (`F.Cu`, `B.Cu`) | 2 (`F.Cu`, `B.Cu`) | PASS |
| Min Track Width (1 oz) | `0.1524 mm` (6 mil; 8 mil MII/Flash safe) | `0.2032 mm` (8 mil) | `0.2100 mm` signal / `0.2500 mm` USB / `0.3500 mm` power | PASS |
| Min Clearance | `0.1524 mm` (6 mil; 8 mil Flash safe) | `0.2032 mm` (8 mil) | `>= 0.2032 mm` (DRC 0) | PASS |
| Min Via Drill / Pad | `0.30 mm / 0.60 mm` | `0.40 mm / 0.75 mm` | `0.4000 mm / 0.7500 mm` (42 vias, `0.175 mm` annular ring) | PASS |
| Copper-to-Edge Clearance | `0.30 mm` | `0.40 mm` | `0.45 mm` zone pullback, `0` edge violations | PASS |
| Solder Mask Clearance | `0.0 mm` (ENIG NSMD) | `0.0 mm` | `0.0 mm`, tented vias | PASS |
| Silkscreen Line / Height | `0.15 mm / 0.80 mm` | `0.152 mm / 0.80 mm` | `0.16 mm / 0.85 mm`, `0` silk-over-pad or silk-overlap | PASS |
| Assembly Sides | Top-only preferred for Flash | `["top"]` | 50/50 footprints on `F.Cu`, `0` on `B.Cu` | PASS |
| ESP32-S3 Antenna Keepout | Full copper/plane keepout | `x = 94.0..100.0 mm` (`F.Cu` & `B.Cu`) | `0` segments, `0` vias, `0` zone fill in keepout | PASS |

## 3. Signal, Power & Return-Path Verification (`pcb-layout-engineer`)
- **USB 2.0 Full-Speed (`12 Mbps`, `J1 -> U5 -> U1`)**: Routed inline from `J1` through `U5` (`USBLC6-4SC6Y` flow-through pads) to `U1` (`IO19`/`IO20`) at `0.25 mm` width over continuous `B.Cu`/`F.Cu` `GND` reference planes (`9.59 mm` / `~60 ps` skew vs `1000 ps` USB FS budget). `CC1`/`CC2` have `5.1k` pulldowns (`R1`, `R2`) and are **not** clamped to `VBUS`.
- **Power Distribution (`VBUS`, `/VBAT`, `/VSYS`, `+3V3`)**: Routed at `0.35 mm` (`> 1.1 A` IPC-2152 outer-layer capacity at `10 C` rise vs `< 350 mA` peak ESP32-S3 BLE/USB current + `227 mA` LiPo charge). Decoupling capacitors (`C1, C7` at `U1`, `C9, C10` within `1.5 mm` of `U2` LGA-14 `VDD`/`VDDIO`, `C2, C5` at `U4`, `C3, C4` at `U3`) have direct solid-pour return paths.
- **Ground Planes & Stitching**: Continuous `F.Cu` + `B.Cu` `GND` pours with `15` dedicated `0.40/0.75 mm` stitching vias eliminating all copper islands (`island_removal_mode 0`) and providing return transitions beside signal layer changes.
- **KiCad 10 DRC**: `0` errors, `0` warnings, `0` unconnected items, `0` schematic parity issues.
