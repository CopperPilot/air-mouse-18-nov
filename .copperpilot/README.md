# AirMouse (`air-mouse-18-nov`) — Project Index

## Overview
Compact handheld wireless BLE/USB-HID AirMouse wand (`air-mouse-18-nov`) built with the `rea-hardware` deterministic hardware-design workflow (`rea-hw` v0.1.0) and targeted at **LionCircuits** 2-layer PCB fabrication + single-sided (top-only) SMT assembly, paired with a 3D-printed snap-fit wand enclosure and collision-verified assembly video, delivered to HSR Layout, Bengaluru.

## Key Workspace & `.copperpilot/` Paths
- Primary KiCad 10 project (root, found automatically by `rea-hw`):
  - `air-mouse-18-nov.kicad_pro`
  - `air-mouse-18-nov.kicad_sch`
  - `air-mouse-18-nov.kicad_pcb`
- Implementation plan: `./.copperpilot/plans/air-mouse-18-nov.plan.md`
- Plan index: `./.copperpilot/PLANS.md`
- BOM, Flash lead-time, panelization, and reference analysis: `./.copperpilot/notes/lioncircuits-bom-and-flash-analysis.md`
- Live LionCircuits quote & cart verification (`PID 256779`): `./.copperpilot/notes/lioncircuits-quote-summary.md`
- Live LionCircuits speed, BOM Flash-stock, and end-to-end timeline survey: `./.copperpilot/notes/lioncircuits-speed-and-bom-survey.md`
- Installed skills:
  - `./.copperpilot/skills/kicad_lib_search/` — local KiCad 10 symbol/footprint/3D model search
  - `./.copperpilot/skills/lioncircuits-order/` — Chrome-driven `order.lioncircuits.com` quoting, BOM/XY upload, procurement review, and cart automation
- Cloned & KiCad-10-upgraded reference projects (`./.copperpilot/references/`):
  - `rea-hardware` (`e3793f001cd0c0cab07b0a70ace91d5a2e3630dd`, MIT) — `rea/spec.yaml` schema, `lioncircuits.yaml` fab profile, `lion.py` live catalog client, `manifold3d` CAD + `rea-hw gates` + `rea-hw video`
  - `atomic14-basic-esp32s3-dev-board` (`7b4804ac3e3b1a7c06fe8769bbc428b05883af2c`, MIT, adoptable) — ESP32-S3-WROOM-1, native USB-C (`IO19`/`IO20`), 5.1k CC pulldowns, EN RC reset, BOOT/RESET buttons, status LEDs, antenna edge keepout
  - `heypcb-esp32-s3-devkit` (`4b01b335b4ec1e0c9e189e1b368ceb6301be8c96`, MIT, adoptable) — USB-C 16P + USBLC6 ESD protection + RC switch debounce
  - `gabouin-perdican` (`b11cc6e8f62889fa7b4b2eb302201418d848a0cc`, MIT, adoptable) — ST LSM6DS3/LSM6DSL LGA-14 3.3V I2C inertial module (`0x6A`, `INT1`/`INT2`, decoupling, I2C pull-ups)
  - Inspection-only cross-checks (`license_blocked_inspect_only` — verified against vendor datasheets, never copied): `haiha-ux-pcb-esp32s3-epaper`, `usb-c-lipo-charger`, `jonaschramm-race-tracker`, `justinjchae-poko`, `robertengineerr-ereader`, `lsm6ds3trc-breakout`

## Core Architecture Decisions
1. **Board Geometry & 2-Up Panelization (`100.0 x 34.0 mm`, R4.0 corners)**:
   - LionCircuits machine PCBA minimum panel size is `100 x 50 mm`. Setting the single wand PCB to `100.0 x 34.0 mm` (instead of `90 x 34 mm`) lets a **2x1 panel** (`100.0 x 87.0 mm` with 3 mm tab gap and two 5 mm breakaway rails) meet the `100 x 50 mm` threshold directly, halving PCB/stencil panel area vs a 2x2 panel.
2. **2-Layer Flash/Rush-Safe Design Rules**:
   - 2-layer FR-4, 1.6 mm thickness, 1 oz copper, **ENIG finish** (mandatory on LionCircuits Flash tier).
   - Design rules set to exceed **both** MII (`6 mil` / `0.35 mm` drill) and Rush/Flash (`8 mil` / `0.40 mm` drill): min track `0.2032 mm` (`8 mil`, signal default `0.25 mm`, power `0.50 mm`), min clearance `0.2032 mm` (`8 mil`), min via `0.40 mm` drill / `0.75 mm` diameter, copper-to-edge `0.40 mm`.
3. **Top-Side-Only SMT Architecture**:
   - All soldered parts placed on `F.Cu` (`assembly_sides: ["top"]`).
   - Off-board 500 mAh `602030` 1S LiPo (`30 x 20 x 6 mm`) nests inside the rear lower shell cavity underneath the PCB and plugs into top-mounted right-angle JST-PH 2P (`S2B-PH-SM4-TB (LF)(SN)`).
4. **Sourcing & Lead-Time Strategy**:
   - Maximize 1-day `isLcPart=True` in-house LionCircuits parts (`LC-USB-TYPEC-16PIN-CONNECTOR`, `USBLC6-4SC6Y`, `MBR0540`, `OS102011MS2QN1`, `RS-03K103JT` 10k, `ERA3AEB222V` 2.2k, `CR0603-FX-1001ELF` 1k, `RC0603FR-10470KL` 470k, `CL10A475KO8NNNC` 4.7uF, `GRM188R6YA106MA73D` 10uF, `19-21/W1D-ANPHY/3T` LED).
   - Active silicon (`ESP32-S3`, `LSM6DSLTR`, `MCP73831T-2ACI/OT`, `AP2112K-3.3TRG1`, `DMP3099L-7`) and SMT switches/JST (`SKRPABE010`, `S2B-PH-SM4-TB (LF)(SN)`, `RC0603FR-07 5K1L`, `CC0603KRX7R9BB104`) are verified `stock=True` on LionCircuits (`10d` distributor feed; zero ESP32 or MEMS IMU modules exist in `isLcPart=True` 1d stock).
   - During Build, use `lioncircuits-order` to empirically quote and compare Full Turnkey (`Procure By LC` + Flash Fab/Assembly) vs Partial/Consigned (`Procure By Me` for 10d actives + Flash 1-2d Fab/Assembly) with HSR Layout, Bengaluru delivery.
