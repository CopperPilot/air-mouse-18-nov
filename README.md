# Wireless Handheld AirMouse

2-layer top-only SMT ESP32-S3 + LSM6DSL BLE/USB-HID air mouse wand with 500 mAh 602030 LiPo and snap-fit 3D-printed enclosure

Generated from photos with [rea-hardware](https://github.com/CopperPilot/rea-hardware): KiCad schematic and PCB, enclosure, manufacturing files, and a gated test suite.

![front: input photo vs build](docs/compare-front.png)

| Front | Rear | Exploded |
|---|---|---|
| ![](docs/render-front.png) | ![](docs/render-rear.png) | ![](docs/render-exploded.png) |

**Build video:** [docs/build-video.mp4](docs/build-video.mp4). Assembly order and insertion paths come from `rea/spec.yaml`, the same ones the collision tests check.

## Verification

Verdict **INCOMPLETE**: 51 pass, 1 warn, 0 fail, 0 error, 6 skipped (generated 2026-11-19T05:18:02Z).

| Gate | Status | Detail |
|---|---|---|
| `spec.valid` Scope contract rea/spec.yaml is complete and consistent | PASS | must_match=8, blocks=5, placements=11, purchased=1, enclosure_parts=4, assembly_steps=6, requirements=5, prompt_chars=11 |
| `inputs.present` Input images and prompt are inside the workspace | PASS | images=1 |
| `brand.clean` No third-party brand marks in names, silkscreen, case or docs | PASS | hits=0 |
| `scope.board_fits` Every board fits inside the product's rounded outline, inside its wall | PASS | boards=1 |
| `sourcing.bom` Every placed part has a live, in-stock part at the fab's parts source | PASS | placed_symbols=46, unique_parts=20, lion_in_house=10, bom_cost_inr=2452.88 |
| `kicad.erc` Schematic ERC: 0 errors | PASS | errors=0, warnings=0 |
| `kicad.drc` PCB DRC with schematic parity + zone refill: 0/0/0 | PASS | errors=0, warnings=0, unconnected=0, parity=0 |
| `kicad.rules` Project rules are no looser than the fab profile; nothing silenced | PASS | fab=lioncircuits, copper_layers=2, tracks=319, vias=42 |
| `board.contract` Board outline, holes and user-facing parts match the spec | PASS | width_mm=100.0, height_mm=34.0 |
| `kicad.models` Every placed footprint has a 3D model on disk | PASS | lcsc_models_misplaced=0, footprints=50, missing=0, unresolved=0, tampered=0 |
| `kicad.refs` Modules with a verified reference symbol use it (no hand-drawn pinouts) | PASS |  |
| `board.antenna` A module's printed antenna sits at the board edge with nothing around it | PASS |  |
| `kicad.parts` Every part sits on the footprint of that exact LCSC part, with its real 3D model (no placeholders) | PASS | parts=46, lcsc_codes=0, wrong_footprint=0, placeholders=0 |
| `board.cable_pinout` Both ends of each board-to-board cable carry the same signal on each wire | PASS |  |
| `board.stackup` The board's layer count, thickness and stackup match the spec and the fab | PASS |  |
| `board.high_speed` Declared high-speed groups (DDR, MIPI, USB) are routed, length-matched and on target impedance | PASS |  |
| `board.user_ports` Every receptacle a person plugs into sits behind a case opening | PASS | user_receptacles:main=1 |
| `board.cc_protection` USB-C CC lines are not clamped to VBUS by a rail-referenced ESD array | PASS |  |
| `board.ground_pins` No ground pin is left unconnected | PASS |  |
| `board.cellular_module` The LTE smart module's ground, supply, antennas, SIM, USB and power key are wired as its maker requires | SKIP |  |
| `board.pd_autonomous` A USB-PD charging input negotiates with no processor running | PASS |  |
| `board.connector_mating` Every connector mates from a known side, toward its cable, with a clear mating zone in its footprint | PASS | connectors:main=1 |
| `board.ddr` LPDDR4/4X/5 routing meets the SoC design guide: every DDR net grouped, delay/length matched, over solid planes, few vias, on impedance | PASS |  |
| `board.height_zones` Parts under an overhead part stay below the zone's height limit | PASS |  |
| `board.port_facing` Every user-facing port's connector opens towards its case opening (3D model) | PASS |  |
| `schematic.plan` The schematic follows a written block plan: every part in one block, each block in its own titled area | PASS | blocks=5, sheets=1, parts_in_blocks=46 |
| `schematic.drawing` The schematic is drawn, not listed: parts wired to their neighbours, sheets that are not crowded | PASS | parts=46, sheets=1, wired_share=0.829, island_share=0.022 |
| `review.design` Datasheet-level design review (CopperPilot validate): no open P0 or P1 findings | SKIP |  |
| `schematic.review` Schematic drawing review (looked at, block by block): no open P0 or P1 findings | SKIP |  |
| `mech.meshes` Enclosure parts exist, are closed solids, and fit the envelope | PASS |  |
| `mech.openings` Every front/rear/edge feature has an opening in the shell, at its size | PASS | features_tested=8 |
| `mech.assembly` Draft assembly: no collisions seated or along insertion paths | PASS | parts=6, pairs=15, sweep_hits=0, min_clearance_mm=0.02 |
| `mech.dfm` Each enclosure part is manufacturable by its process (walls, build size) | PASS |  |
| `fidelity.dims` Key proportions (bezel, edge and centre thickness, overall size) match the reference | PASS | overall_width=105.0, overall_height=39.4, overall_depth=19.18, edge_thickness=18.5, center_thickness=18.95, corner_radiu |
| `integration.assembly` Final assembly with the KiCad-exported PCBA: no collisions | PASS | parts=6, pairs=15, sweep_hits=0, min_clearance_mm=0.02 |
| `integration.cables` Every cable joins two real connectors and fits its route in every pose | PASS |  |
| `integration.actuators` Every button, crown, dial or sensor window physically works its part | PASS |  |
| `integration.ports` Every port opening has its connector right behind it (a plug can mate) | PASS | ports_tested=1 |
| `integration.mating` Every connector faces what mates with it, and every mounting hole sits on a boss (checked on the 3D models) | PASS | checked=5 |
| `integration.band` A wrist band closes round the wrist, its sensor faces the wrist, and a slide-on charger meets its contacts | PASS |  |
| `integration.retention` Every assembled part is held in place by something real (snap, clip, screw, adhesive, press fit, captured) | PASS |  |
| `integration.rf` A radio's antenna is not sealed inside metal (an RF window exists) | PASS |  |
| `integration.battery_fill` In a laptop- or tablet-sized product the battery fills the free space at its height | PASS | fill=0.17, cavity_mm2=3535, battery_mm2=600, free_mm2=2935 |
| `integration.camera_view` Every camera sees out: its whole field of view clears the case | PASS |  |
| `integration.containment` Nothing internal crosses the outer skin (only keys, windows, lenses and port parts show through) | PASS | checked=2 |
| `fab.package` Gerbers, drill, BOM and CPL exist and agree with the PCB | WARN | bom_lines=20, placements=46, gerber_files=14 |
| `video.build` 3D build video exists and actually shows motion | PASS | seconds=33.2, frames=996, moving_fraction=0.88 |
| `film.motion` Build film: no part passes through another, camera outside every part, product in frame and facing the viewer, no z-fighting | SKIP |  |
| `tests.integrity` Generated test suite is the rea template, unmodified | PASS |  |
| `fidelity.judge` Independent visual judge: renders match the reference photos | SKIP |  |
| `board.fit` Internal board: the outline fits the space the vehicle model gives it | PASS | applies=False |
| `film.review` Film critic: a viewer understands the product from the build film | SKIP |  |
| `spec.locked` Scope contract unchanged since scope (or changes justified) | PASS | changed_keys=0 |
| `system.valid` System spec: modules, interfaces, power tree, assembly order are consistent | PASS |  |
| `system.modules` Every built module passes all of its own gates | PASS |  |
| `system.assembly` Modules do not collide with each other, seated or along system insertion paths | PASS |  |
| `system.cables` Every inter-module cable plugs into a real port on each module and is long enough | PASS |  |
| `system.film` System film: the camera never inside a module | PASS |  |

Run them yourself: `pip install rea-hardware[video]` then `make test` (one pytest case per gate).

## Bill of materials

20 lines; full file: `fab/air-mouse-18-nov-bom.csv`.

| Designators | Part | LCSC |
|---|---|---|
| C1,C2 | 10uF |  |
| C7,C8,C9,C10,C11,C12,C13,C14 | 100nF |  |
| C3,C4,C5,C6 | 4.7uF |  |
| D1 | MBR0540 |  |
| D2,D3 | 19-21/W1D-ANPHY/3T |  |
| J1 | LC-USB-TYPEC-16PIN-CONNECTOR |  |
| J2 | S2B-PH-SM4-TB (LF)(SN) |  |
| Q1 | DMP3099L-7 |  |
| R1,R2 | 5.1k |  |
| R7,R8,R9,R10 | 10k |  |
| R11,R12 | 1k |  |
| R13,R14 | 470k |  |
| R3,R4,R5,R6 | 2.2k |  |
| SW1 | PCM12SMTR |  |
| SW2,SW3,SW4,SW5,SW6,SW7 | KMR211NGLFS |  |
| U1 | ESP32-S3 |  |
| U2 | LSM6DSLTR |  |
| U3 | mcp73831t-2aci/ot |  |
| U4 | ap2112k-3.3trg1 |  |
| U5 | USBLC6-4SC6Y |  |

Off-board parts:

- **lipo_602030**: 500 mAh 3.7 V 1S 602030 LiPo Pouch Battery with PCM and 2-Pin JST-PH 2.0 mm Plug  (https://robu.in/product-category/batteries/lipo-batteries/)

## Manufacture

Fab profile: `lioncircuits`, 2 layers, 1.6 mm. Upload `fab/*-gerbers.zip`, then the BOM and CPL CSVs for assembly. Print the enclosure STLs in `case/out/` (fdm).

## Rebuild

```
make all      # case, fab, renders, video, tests, README
make test     # gates only
```

## Scope

- In scope: left click button, right click button, scroll mode button, recenter trigger button, USB-C charging and HID port, side power slide switch, charge indicator LED window, status BLE LED window
- Out of scope: production BLE/USB HID firmware application code, injection-molding draft-angle tooling
- Decision: PCB wand size for LionCircuits automated SMT? -> 100.0 x 34.0 mm R4.0 single board -> 2x1 100.0 x 87.0 mm mouse-bite panel (Meets LionCircuits 100 x 50 mm machine PCBA minimum in a 2-up panel instead of a 4-up 2x2 panel, cutting PCB/stencil area by 48%)
- Decision: Power slide switch package? -> C&K PCM12SMTR gull-wing SMT side-slide switch instead of through-hole OS102011MS2QN1 (Preserves 100% pure top-side SMT assembly with official KiCad 10 STEP model)
- Decision: Tactile switch family? -> C&K KMR211NGLFS 4.2x2.8 mm gull-wing SMT tactile switch (In-stock on LionCircuits with exact 1:1 stock KiCad 10 footprint and STEP 3D model)
- Decision: Design rule floor? -> 0.2032 mm (8 mil) track/clearance and 0.40/0.75 mm vias (Passes every LionCircuits tier simultaneously (MII, Custom, Rush, and 1-2d Flash ENIG))

Not affiliated with or endorsed by the maker of any product shown in the reference photos.
