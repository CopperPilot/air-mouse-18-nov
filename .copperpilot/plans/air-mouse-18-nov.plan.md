---
name: AirMouse Handheld Wireless/USB Design & LionCircuits Flash Build
overview: >-
  End-to-end plan to design, verify, enclose, animate, and quote a 2-layer top-side-only SMT ESP32-S3 + LSM6DSL AirMouse
  (`100.0 x 34.0 mm` wand, 2x1 panelized for LionCircuits Flash PCBA) using the `rea-hardware` deterministic workflow.
  Covers schematic capture (ERC 0), 2-layer Rush/Flash-compliant PCB layout (DRC 0, 3D models complete), snap-fit
  3D-printed wand enclosure + assembly/fit video iteration, live `order.lioncircuits.com` quoting/cart validation for
  HSR Layout Bengaluru delivery, and Git checkpoints to `CopperPilot/air-mouse-18-nov`.
todos:
  - id: git-and-oracle-init
    content: >-
      Request Git/GitHub permission once, initialize local Git repo + private `CopperPilot/air-mouse-18-nov` remote, and
      write `.copperpilot/oracle/` (`design-oracle.json`, `provenance.jsonl`, `gates.json`) plus `rea/spec.yaml`
      contract (`spec.valid`, `brand.clean`).
    status: done
  - id: custom-footprints-and-3d-check
    content: >-
      Verify all KiCad 10 symbols, footprints, pad-to-pin maps, and exact 3D models (`LC-USB-TYPEC-16PIN-CONNECTOR`,
      `OS102011MS2QN1`, `SKRPABE010`, `LSM6DSLTR`, `ESP32-S3`, `S2B-PH-SM4-TB`) in a project-local library if any stock
      footprint differs from datasheet land patterns.
    status: done
  - id: schematic-capture-and-erc
    content: >-
      Capture the 5-block schematic (`USB-C + ESD`, `LiPo Charger + Load-Share + 3.3V LDO + Power Switch`,
      `ESP32-S3-WROOM-1 Core + VBAT Sense`, `LSM6DSL 6-Axis IMU`, `Buttons + Status LEDs`) in staging, assign verified
      LionCircuits MPNs/footprints, pass `run_erc` (0 errors/warnings), `validate_schematic_layout`, and senior
      `schematic-reviewer` sweep, then promote and commit.
    status: done
  - id: pcb-setup-placement-and-3d
    content: >-
      Configure 2-layer 1.6 mm ENIG Rush/Flash-safe design rules (`0.2032 mm` / 8 mil min track & clearance, `0.40/0.75
      mm` vias, `0.40 mm` edge clearance), draw `100.0 x 34.0 mm` R4.0 outline + M2 mounting holes + ESP32 antenna
      keepout, place all components on `F.Cu` per `rea/spec.yaml` ergonomics, and verify 3D models via
      `review_pcb_footprint_3d_model`.
    status: done
  - id: pcb-routing-zones-and-drc
    content: >-
      Route net groups headlessly via FreeRouting (`USB_D+/D-` 90-ohm-approximated short matched pair first, then power
      rails `VBUS`/`VBAT`/`VSYS`/`+3V3`, then `I2C`/interrupts/buttons), pour `F.Cu`/`B.Cu` `GND` zones with stitching
      vias (outside antenna keepout), clear all silkscreen/DFM checks, and pass `run_drc` (0 violations, 0 unconnected,
      0 parity errors).
    status: done
  - id: enclosure-cad-and-video-loop
    content: >-
      Build parametric snap-fit wand enclosure (`case/generate_case.py` -> `bottom_shell.stl`, `top_shell.stl`,
      `button_tree.stl`, `power_slider.stl`, plus `602030` LiPo model), run `rea-hw gates` (`mech.meshes`,
      `mech.openings`, `mech.assembly`, `integration.assembly`) and `rea-hw video`, inspect rendered frames/video with
      `read_image`, and iterate snaps/bosses/clearances until collision-free and visually verified.
    status: done
  - id: fab-package-and-lioncircuits-cart
    content: >-
      Generate `fab/` artifacts + 2x1 (`100 x 87 mm`) panelized Gerbers/BOM/CPL via `rea-hw fab`, confirm billing
      account in Chrome if `selected_billing_id` is null, upload to `order.lioncircuits.com` via `lioncircuits-order`,
      compare Flash (`1-2d`/`2-3d`) vs Standard (`5-6d`) lead times and HSR Layout Bengaluru shipping/total INR costs,
      add final approved configuration to cart, run full `rea-hw gates` + `pytest`, and push final Git commits.
    status: done
overall_status: completed
---

# Implementation Plan — AirMouse (`air-mouse-18-nov`)

## 1. Scope & Product Architecture

### In Scope
- **`rea-hardware` Contract & Gates**: Full `rea/spec.yaml` contract (`fab.profile: lioncircuits`, `layers: 2`, `assembly_sides: ["top"]`) verified by `rea-hw gates` and `tests/test_design.py`.
- **2-Layer Top-Only SMT PCBA (`100.0 x 34.0 mm`, R4.0 corners)**:
  - Sized at `100.0 x 34.0 mm` so a **2x1 mouse-bite panel (`100.0 x 87.0 mm`)** satisfies LionCircuits' `100 x 50 mm` automated SMT minimum with half the board area of a 2x2 panel.
  - Designed to `0.2032 mm` (`8 mil`) minimum track/space and `0.40 mm / 0.75 mm` minimum via so the board passes **every** LionCircuits tier (`MII`, `Custom`, `Rush`, and **`1-2d` Flash** with ENIG + 1 oz Cu).
- **Complete Handheld AirMouse Electronics**:
  - `U1` (`ESP32-S3`, 8 MB Flash, PCB antenna at front nose keepout): BLE HID + native USB 2.0 Full-Speed HID (`IO19`/`IO20`) + `VBAT_ADC` sense.
  - `U2` (`LSM6DSLTR`, LGA-14): 6-axis 3D accelerometer + 3D gyroscope over 400 kHz I2C (`0x6A`, `SDA`/`SCL` with `2.2k` pull-ups, `INT1`/`INT2` hardware motion interrupts) placed near the wand's ergonomic grip center.
  - `J1` (`LC-USB-TYPEC-16PIN-CONNECTOR`) + `U5` (`USBLC6-4SC6Y`) + `R1, R2` (`5.1k` CC1/CC2) at rear tail edge (`x = 0` or `y = 100 mm`) for wired use, flashing, and charging.
  - `U3` (`MCP73831T-2ACI/OT`, `227 mA` ~`0.45C` charge via 2x series `2.2k` = `4.4k`) + `Q1` (`DMP3099L-7`) & `D1` (`MBR0540`) automatic USB/LiPo load-sharing + `SW1` (`OS102011MS2QN1` side slide switch gating `LDO_EN` so charging continues when switched off) + `U4` (`AP2112K-3.3TRG1` 600 mA LDO) + `J2` (`S2B-PH-SM4-TB (LF)(SN)` JST-PH 2P).
  - Ergonomic Top Controls (`SW2` Left Click, `SW3` Right Click, `SW4` Scroll/DPI Hold, `SW5` Recenter/Trigger) + Recessed Service Buttons (`SW6` `BOOT/IO0`, `SW7` `RESET/EN`) + `D2` (`CHG` LED) & `D3` (`STATUS/BLE` LED).
- **3D-Printed Snap-Fit Wand Enclosure & Assembly Video**:
  - Parametric `manifold3d` generator (`case/generate_case.py`) producing watertight `bottom_shell.stl` (with cradled `30 x 20 x 6 mm` `602030` 500 mAh LiPo bay, cable channel, and M2 PCB bosses/locating pins), `top_shell.stl` (cantilever snap-fits, USB-C tail opening, side slide-switch slot, LED light-pipe windows, pinhole reset/boot access), `button_cap_cluster.stl` (living-hinge L/R/Scroll/Recenter actuator paddles), and `power_slider_cap.stl`.
  - Collision-checked along every insertion vector (`mech.assembly`, `integration.assembly` against real KiCad-exported populated PCBA mesh) and rendered into `docs/build-video.mp4` (`rea-hw video` / `rea-hw film`) for visual VLM feedback iteration.
- **Live LionCircuits Portal Validation & Cart**:
  - Automated upload via `.copperpilot/skills/lioncircuits-order/main.py` (`project-new`, `quote-set`, `build-time`, `bom-upload`, `xy-upload`, `procurement-read`, `summary-read`, `add-to-cart`), recording exact Flash vs Standard lead times and INR pricing shipped to HSR Layout, Bengaluru.

### Out of Scope (Unless Requested Later)
- Production ESP-IDF / Arduino BLE+USB HID firmware implementation (hardware pin assignments, native USB D+/D-, strapping pins, and `INT1`/`INT2` wake lines are verified firmware-ready).
- Injection-molding tooling DFM (enclosure targets FDM/SLA/MJF 3D printing).

### System Architecture Diagram
```mermaid
flowchart LR
  subgraph Tail["Rear Tail: USB-C & LiPo Power Path"]
    USBC["J1 USB-C 16P\n+ R1/R2 5.1k CC"] --> ESD["U5 USBLC6-4SC6Y\nVBUS & D+/D- ESD"]
    ESD -->|VBUS 5V| CHG["U3 MCP73831\n227mA CC/CV (4.4k)"]
    BATT["BT1 500mAh 602030 LiPo\nJ2 JST-PH 2P"] <-->|VBAT| CHG
    ESD -->|D1 MBR0540| VSYS["Load Share Node\nQ1 DMP3099L P-FET"]
    BATT -->|Q1 Ideal Path| VSYS
    SW1["SW1 Power Slide\nOS102011MS2QN1"] -->|EN| LDO["U4 AP2112K-3.3\n600mA LDO"]
    VSYS --> LDO
    CHG -->|STAT| D2["D2 CHG LED"]
  end

  subgraph Core["Wand Center & Nose: Sensing, Controls & RF"]
    LDO -->|+3V3| MCU["U1 ESP32-S3-WROOM-1\nBLE 5.0 + Native USB HID\n(Antenna at Front Nose)"]
    LDO -->|+3V3| IMU["U2 LSM6DSLTR\n6-Axis Accel+Gyro (0x6A)"]
    ESD <-->|USB_DP IO20 / USB_DN IO19| MCU
    IMU <-->|I2C SDA IO8 / SCL IO9 + INT1/INT2| MCU
    BTNS["SW2 L / SW3 R / SW4 Scroll / SW5 Recenter\n+ SW6 BOOT (IO0) / SW7 RST (EN)"] --> MCU
    BATT -->|R13/R14 470k/470k + C11| MCU
    MCU --> D3["D3 BLE/Status LED"]
  end
```

---

## 2. Reference Evidence & Legal Disposition

All references are already cloned and upgraded to KiCad 10 (`10.0.3`) under `./.copperpilot/references/`:
- **Adoptable MIT Oracles**:
  - `rea-hardware` (`e3793f00`): workflow contract (`rea/spec.yaml`), `lioncircuits.yaml` rules, `lion.py` live part checker, CAD/video/gate engine.
  - `atomic14-basic-esp32s3-dev-board` (`7b4804ac`): `ESP32-S3-WROOM-1` pinout, native USB (`IO19` D-, `IO20` D+), `5.1k` CC1/CC2, `EN` RC reset, `IO0` boot switch, PCB edge antenna keepout.
  - `heypcb-esp32-s3-devkit` (`4b01b335`): USB-C 16P + `USBLC6` ESD clamp routing and button RC hardware debounce.
  - `gabouin-perdican` (`b11cc6e8`): `LSM6DS3`/`LSM6DSL` LGA-14 3.3V I2C schematic (`VDD`/`VDDIO` decoupling, `CS=+3V3`, `SA0=GND` -> `0x6A`, `SDX`/`SCX=GND`, `INT1`/`INT2`).
- **Datasheet-Synthesized Block (Cross-Checked Against Inspection-Only Repos)**:
  - `MCP73831T-2ACI/OT` + `DMP3099L-7`/`MBR0540` load sharing + `AP2112K-3.3TRG1` LDO gated by `SW1` + `470k/470k` `VBAT_ADC` divider synthesized directly from Microchip DS20001984H and Diodes AP2112 datasheets (cross-checked for omissions only against `haiha-ux-pcb-esp32s3-epaper`, `usb-c-lipo-charger`, and `robertengineerr-ereader`).
- **Identity Gate**: Zero third-party logos, author names, URLs, or fab QR marks copied anywhere in schematic, PCB silkscreen, 3D models, or title blocks (`brand.clean`).

---

## 3. Incremental Build Units & Verification Gates

Every primary KiCad mutation executes strictly inside `.copperpilot/tmp/staging/<operation-id>/candidate/`, passes unit verification, promotes atomically to `air-mouse-18-nov.kicad_*`, verifies primary read-back, deletes staging, and creates a Git commit ending with the `Co-Authored-By: CopperPilot <noreply@copperpilot.ai>` trailer.

### Unit 1 — Git Repo Setup, Oracle Records & `rea/spec.yaml` Contract
- **Prerequisite Gate**: Ask user once via `ask_user_question` for permission to initialize local Git, create private `github.com/CopperPilot/air-mouse-18-nov` via `gh repo create --private`, and commit verified checkpoints.
- **Deliverables**:
  - `.copperpilot/oracle/design-oracle.json`, `provenance.jsonl`, `gates.json`.
  - `rea/spec.yaml` defining envelope (`105.0 x 39.0 x 18.5 mm` wand; oriented `width_mm: 39.0, height_mm: 105.0, depth_mm: 18.5` or `105.0 x 39.0 x 18.5 mm` consistently across board/world frames), board (`100.0 x 34.0 mm`, R4.0, 4x M2 NPTH/PTH mounting holes), all 32 SMT parts with verified LionCircuits MPNs, off-board `602030` LiPo (`purchased`), 4 enclosure STLs, actuators for `SW1..SW5` + LED windows + USB-C port, and collision-free assembly sequence.
- **Exit Check**: `rea-hw gates --stage scope,sourcing` passes (`spec.valid`, `brand.clean`, `sourcing.bom` against live LionCircuits catalog).

### Unit 2 — Symbol, Footprint & 3D Model Audit / Local Library Prep
- **Skill Gate**: Load `schematic-engineer` (`Design sequence`) and `schematic-conventions` (`Default conventions`) via `load_server_skill`.
- **Deliverables**:
  - Verify stock KiCad 10 symbols, footprints, and `${KICAD10_3DMODEL_DIR}` STEP/WRL models via `kicad_lib_search` for every BOM line.
  - Create project-local `libs/air_mouse.kicad_sym` / `libs/air_mouse.pretty` (staged and registered in `sym-lib-table` / `fp-lib-table`) only where stock footprints differ from datasheet land patterns (e.g., `LC-USB-TYPEC-16PIN-CONNECTOR` / `OS102011MS2QN1` / `SKRPABE010`), ensuring exact pad numbering, courtyard, silkscreen pin-1/polarity marks outside component bodies, and exact 3D model alignment.
- **Exit Check**: All 19 unique MPNs resolve to verified footprints with 1:1 pin-pad parity and valid 3D models.

### Unit 3 — Complete Schematic Capture & Senior Review (`ERC 0`)
- **Deliverables** (staged in `air-mouse-18-nov.kicad_sch` on A3 sheet, framed into 5 clean left-to-right functional blocks via `apply_kicad_schematic_batch` + `draw_schematic_module_frame`):
  1. `USB-C INPUT & ESD`: `J1`, `R1/R2` (`5.1k` on `CC1`/`CC2`), `U5` (`USBLC6-4SC6Y` clamping `VBUS` and `USB_DP`/`USB_DN`), `C2` (`10uF`), `PWR_FLAG`s.
  2. `LIPO CHARGER, LOAD SHARE & 3.3V LDO`: `U3` (`MCP73831T-2ACI/OT`), `R5+R6` (`2.2k + 2.2k = 4.4k` -> `227 mA`), `D2` + `R11` (`1k` `CHG` LED), `J2` (`S2B-PH-SM4-TB`), `C3` (`4.7uF`), `Q1` (`DMP3099L-7`), `D1` (`MBR0540`), `R8` (`10k`), `C4/C6` (`4.7uF`), `SW1` (`OS102011MS2QN1`) + `R9` (`10k`) driving `U4` (`AP2112K-3.3TRG1`), `C5` (`4.7uF`).
  3. `ESP32-S3-WROOM-1 CORE & VBAT SENSE`: `U1` (`ESP32-S3`), `C1` (`10uF`) + `C7` (`100nF`), `R7` (`10k`) + `C8` (`100nF`) on `EN`, `R10` (`10k`) on `IO0`, `R13/R14` (`470k/470k`) + `C11` (`100nF`) to `IO1` (`ADC1_CH0`), strapping pins (`IO3`, `IO45`, `IO46`) verified unpulled/safe, unused pins marked with `no_connect`.
  4. `6-AXIS IMU (LSM6DSL)`: `U2` (`LSM6DSLTR`), `C9/C10` (`100nF` on `VDD`/`VDDIO`), `CS=+3V3`, `SDO/SA0=GND` (`0x6A`), `SDX/SCX=GND`, `R3/R4` (`2.2k` pull-ups on `I2C_SDA` `IO8` / `I2C_SCL` `IO9`), `INT1` -> `IO4`, `INT2` -> `IO5`.
  5. `USER CONTROLS & STATUS`: `SW2` (`BTN_L` -> `IO6`), `SW3` (`BTN_R` -> `IO7`), `SW4` (`BTN_SCROLL` -> `IO15`), `SW5` (`BTN_RECENTER` -> `IO16`) with `100nF` debounce caps (`C12..C14`), `SW6` (`BOOT` -> `IO0`), `SW7` (`RESET` -> `EN`), `D3` + `R12` (`1k` `STATUS` LED -> `IO2`).
- **Exit Check**: Load `schematic-engineer` (`The omission sweep`) and `schematic-reviewer` (`Review sequence`); `run_erc` = **0 errors, 0 warnings**; `validate_schematic_layout` = **0 issues**; `rea-hw gates --only kicad.erc,schematic.drawing` pass. Promote & Git commit.

### Unit 4 — PCB Constraints, Outline, Top-Only Placement & 3D Verification
- **Skill Gate**: Load `pcb-layout-engineer` (`Layout sequence`) via `load_server_skill`.
- **Deliverables** (staged in `air-mouse-18-nov.kicad_pro` & `.kicad_pcb`):
  - Set 2-layer 1.6 mm stackup & LionCircuits Rush/Flash-safe design rules (`min_track_width: 0.2032 mm`, `min_clearance: 0.2032 mm`, `min_through_hole_diameter: 0.40 mm`, `min_via_diameter: 0.75 mm`, `min_via_annular_width: 0.175 mm`, `copper_edge_clearance: 0.40 mm`, `silk_clearance: 0.20 mm`).
  - Draw `100.0 x 34.0 mm` (R4.0) `Edge.Cuts` outline, 4x M2 mounting holes (`drill 2.2 mm`), and full-layer copper/footprint keepout under `U1`'s PCB antenna protruding at the front nose edge (`x = 100 mm` end, >= 15 mm side clearance).
  - `sync_schematic_to_pcb` (strict) and place **100% of components on `F.Cu`**:
    - Front nose (`x = 78..100 mm`): `U1` (`ESP32-S3`) with antenna overhanging the nose keepout.
    - Thumb/Index button zone (`x = 48..74 mm`): `SW2` (Left), `SW3` (Right) side-by-side, `SW4` (Scroll) & `SW5` (Recenter) centered below them, `D3` Status LED.
    - Grip center (`x = 38..48 mm`): `U2` (`LSM6DSLTR`) aligned orthogonally on wand centerline with `C9/C10` within `1.5 mm` of `VDD`/`VDDIO`.
    - Power & Side Switch zone (`x = 14..36 mm`): `SW1` on left board edge (`y = 0` or `34 mm`), `U4` LDO, `Q1`/`D1`, `U3` charger, `D2` Charge LED, `J2` JST-PH facing interior cable slot, `SW6`/`SW7` service buttons.
    - Rear tail (`x = 0..14 mm`): `J1` USB-C mouth flush at `x = 0` tail edge -> `U5` `USBLC6-4SC6Y` inline -> straight path toward `U1`.
  - Assign & verify 3D models for every footprint via `review_pcb_footprint_3d_model`.
- **Exit Check**: `query_design(what="overlaps")` = 0 overlaps/out-of-bounds; `rea-hw gates --only kicad.rules,board.contract,kicad.models` pass. Promote & Git commit.

### Unit 5 — Surgical FreeRouting, Copper Pours, Silk Cleanup & DFM (`DRC 0`)
- **Deliverables**:
  - Install/diagnose `kicad_autorouter` (Java 25 verified). Route net-group by net-group on staged PCB:
    1. High-speed differential USB (`USB_DP`, `USB_DN`) with tight symmetry (`lengths --target-skew-mm 0.5`).
    2. Power net class (`VBUS`, `VBAT`, `VSYS`, `+3V3` at `0.50 mm` width).
    3. Signal nets (`I2C_SDA`, `I2C_SCL`, `IMU_INT1`, `IMU_INT2`, buttons, LEDs at `0.25 mm` width).
  - Add `GND` copper zones on `F.Cu` and `B.Cu` (respecting `0.40 mm` edge pullback and `U1` antenna keepout on both layers), add GND return/stitching vias (`0.40/0.75 mm`), refill zones via `fill_pcb_zones`.
  - Load `pcb-layout-engineer` (`Cleanup and verification`) and `pcb-dfm-engineer` (`Sequence`): arrange all `F.SilkS` designators (`>= 0.8 mm` height, `0.152 mm` stroke, zero silk-over-pad or silk-overlap) and verify visible pin-1/cathode polarity marks next to `U1..U5`, `Q1`, `D1..D3`, `J1`, `J2`.
- **Exit Check**: `run_drc` = **0 errors, 0 warnings, 0 unconnected, 0 schematic parity issues**; `rea-hw gates --only kicad.drc` passes. Promote & Git commit.

### Unit 6 — Parametric 3D Snap-Fit Enclosure & Assembly Video Feedback Loop
- **Deliverables**:
  - Author `case/generate_case.py` using `rea_hardware.cad` (`manifold3d`) to build watertight STLs in `case/out/`:
    - `bottom_shell.stl`: ergonomic rounded wand (`105 x 39 x 11 mm`), recessed `602030` LiPo cradle (`31.5 x 21.5 x 6.5 mm` pocket + wire routing notch under PCB), 4x PCB support bosses (`Z` standoff `6.8 mm` clearing battery with `>= 0.8 mm` air gap) + 2x M2 alignment posts + snap-fit catch ledges.
    - `top_shell.stl`: contoured upper shell (`105 x 39 x 7.5 mm`), 4x cantilever snap hooks engaging `bottom_shell`, USB-C stadium cutout at rear tail, side slot for `SW1` slider, actuator cutouts for `SW2..SW5`, LED windows over `D2/D3`, `1.6 mm` pinholes over `SW6/SW7`.
    - `button_cap_cluster.stl`: 4-key tactile button frame captured between PCBA switches (`SW2..SW5`) and `top_shell` with `0.25 mm` actuation pre-clearance.
    - `power_slider_cap.stl`: captured side slide knob engaging `SW1`'s actuator stem.
    - `case/purchased/lipo_602030.stl`: accurate `30 x 20 x 6 mm` pouch cell + JST lead clearance volume.
  - Run `rea-hw gates --stage mechanical,integration` (`mech.meshes`, `mech.openings`, `mech.assembly`, `integration.assembly`) + `rea-hw render` + `rea-hw video`.
  - Inspect rendered views and extracted video frames with `read_image`; iterate boss heights, button plungers, USB-C bezel lip, and snap-hook interference until zero collisions occur along any insertion trajectory and visual assembly is clean.
- **Exit Check**: All mechanical, integration, render, and `video.build` gates pass (`docs/build-video.mp4` verified). Commit to Git.

### Unit 7 — 2x1 Panel Fab Export, Live LionCircuits Quoting, Cart & Final Release
- **Deliverables**:
  - Run `rea-hw fab` to generate `fab/` outputs: single-board + **2x1 panelized (`100.0 x 87.0 mm`)** Gerbers/Excellon drill zip, LionCircuits-formatted BOM CSV, top-side CPL XY CSV, populated STEP, and schematic PDF.
  - Run `.copperpilot/skills/lioncircuits-order/main.py preflight` and `projects`.
  - **Human Billing Gate (if `selected_billing_id` is still `null`)**: Prompt user once to select/create their HSR Layout, Bengaluru billing/shipping profile in the CopperPilot Chrome window.
  - Upload project (`project-new --layers 2`), configure **ENIG, 1.6 mm, 1 oz, Top-only SMT**, upload BOM + Top XY, inspect `procurement-read` (`not_available == []`), and record exact numbers for:
    1. **Flash (`1-2 Days` / `2-3 Days`) Fab + Assembly + `Procure By LC`** (with Standard vs Premium Bengaluru shipping).
    2. **Flash (`1-2 Days`) Fab/Assembly with `Partial Procure` / `Procure By Me`** vs **Standard (`5-6 Days`) Full Turnkey** so the user sees the exact cost vs calendar-day trade-off.
  - Confirm with user via `ask_user_question` before finalizing Flash/quantity surcharge options if needed per `lioncircuits-order` hard rules, execute `add-to-cart` + `cart-list` (removing any temporary comparison drafts so only the final project remains in cart; **never** clicking Pay/Proceed), run full `rea-hw gates` + `pytest`, write final cost/lead-time report to `.copperpilot/notes/lioncircuits-quote-summary.md`, and push final Git commit to `CopperPilot/air-mouse-18-nov`.