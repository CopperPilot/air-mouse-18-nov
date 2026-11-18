# LionCircuits BOM, Flash Lead-Time, Panelization & Reference Analysis

## 1. Empirical LionCircuits Flash Fabrication & Procurement Findings

Live queries against LionCircuits' part catalog (`rea-hw lion-parts` / `https://www.lioncircuits.com/parts/search`) and `lioncircuits-order` portal guidelines establish two distinct lead-time buckets:

1. **PCB Fabrication & SMT Assembly (`1-2 Days` / `2-3 Days` Flash)**:
   - LionCircuits Flash tier requires **ENIG surface finish** and **<= 2 oz outer copper**.
   - LionCircuits `rush` / Flash geometrical floor (`lioncircuits.yaml`) requires **>= 8 mil (`0.2032 mm`)** minimum track width and spacing, **>= 0.40 mm** minimum mechanical drill, **>= 0.152 mm** annular ring (`>= 0.72 mm` via pad), and **>= 0.30 mm** copper-to-edge clearance. Designing to `0.2032 mm` (`8 mil`) min track/clearance and `0.40 mm / 0.75 mm` vias guarantees compatibility across **MII, Custom, Rush, and Flash** tiers with zero DFM exceptions.
2. **Component Procurement (`isLcPart=True` 1-Day In-House vs `10d` Distributor Stock)**:
   - Across 253 in-stock MCU entries and 323 in-stock IMU entries in LionCircuits' live catalog, **zero bare ESP32-S3 modules or 6-axis MEMS IMUs carry `isLcPart=True` (1-day in-house stock)**; all active silicon (`ESP32-S3`, `LSM6DSLTR`, `MCP73831T-2ACI/OT`, `AP2112K-3.3TRG1`, `DMP3099L-7`) is fulfilled from LionCircuits' live turnkey distributor feed (`stock=True`, `lead_time=10d`).
   - Conversely, USB-C receptacle, USB ESD array, Schottky load-share diode, slide switch, LEDs, and core 0603 R/C values **do** exist in LionCircuits' 1-day `isLcPart=True` inventory.
   - **BOM Consolidation Optimization**:
     - Use two `ERA3AEB222V` (`2.2 kOhm`, `1d` LC stock) in series (`4.4 kOhm`) on `MCP73831 PROG` to program `I_REG = 1000 V / 4.4 kOhm = 227 mA` (`0.45C` safe charge rate for the 500 mAh `602030` LiPo) while reusing the exact same MPN for `I2C_SDA`/`I2C_SCL` pull-ups—eliminating a separate `4.7k` 10-day line.
     - Use `CL10A475KO8NNNC` (`4.7 uF 16V X5R 0603`, `1d` LC stock) across charger input/output, LDO input/output, and EN RC delay (`10k * 4.7uF = 47 ms` clean reset pulse, or `100nF` where fast debounce is needed), plus `GRM188R6YA106MA73D` (`10 uF 35V X5R 0603`, `1d` LC stock) for ESP32-S3 bulk rail decoupling.
   - **Fastest End-to-End Delivery Comparison (HSR Layout, Bengaluru)**:
     - Since LionCircuits dispatches within Bengaluru (`Standard` 2-3d free vs `Premium` 1-2d local courier), we will upload the exact design via `lioncircuits-order` and compare:
       1. **Full Turnkey (`Procure By LC` + Flash `1-2d` / `2-3d` Fab+Assembly)**: zero user sourcing effort; gated by 10-day distributor parts if LionCircuits does not hold unmarked shelf stock on `procurement-read`.
       2. **Hybrid / Partial Procure (`1-2d` Flash Fab + In-House LC Parts, local Bengaluru 1-day courier of ESP32-S3 + LSM6DSL + MCP73831 if desired)** vs **Standard `5-6d` Turnkey**: exact INR cost and calendar-day breakdown extracted directly from `summary-read` before `add-to-cart`.

---

## 2. Panelization & Mechanical Envelope Optimization (`100.0 x 34.0 mm`)

| Parameter | Naive `90 x 34 mm` Wand | Optimized `100.0 x 34.0 mm` Wand | Why It Matters on LionCircuits |
|---|---|---|---|
| Single PCB size | `90.0 x 34.0 mm` | `100.0 x 34.0 mm` (R4.0 corners) | +10 mm length improves palm ergonomics and antenna clearance from hand |
| LC Machine PCBA Min | `100.0 x 50.0 mm` | `100.0 x 50.0 mm` | Sub-`100x50 mm` panels cannot run on automated SMT lines without panelizing |
| Panel array needed | `2 x 2` (4-up = `191 x 87 mm`) | **`2 x 1` (2-up = `100.0 x 87.0 mm`)** | `2*34 + 3 (gap) + 2*(5 rail + 3 tab) = 87 mm >= 50 mm`; width `100 mm >= 100 mm` |
| Panel area per 5 panels | `166.2 cm^2` per panel (20 boards) | **`87.0 cm^2` per panel (10 boards)** | Cuts panel area by **48%**, reducing Flash fabrication & stencil cost while hitting exact 10-board prototype qty (5 panels x 2-up) |
| Enclosure outer size | ~`95 x 39 x 18.5 mm` | **`105.0 x 39.0 x 18.5 mm`** | Comfortably houses `100x34x1.6` PCBA above `30x20x6` mm 500 mAh `602030` LiPo |

---

## 3. Verified Bill of Materials (All Top-Side SMT, Live LionCircuits MPNs)

| RefDes | Qty | Value / Role | Package / KiCad Footprint | LionCircuits MPN | Manufacturer | LC Stock | In-House (`isLcPart`) | Lead Time | Unit INR |
|---|---|---|---|---|---|---|---|---|---|
| `U1` | 1 | ESP32-S3-WROOM-1 (8 MB Flash, PCB Antenna, BLE + Native USB HID) | Espressif WROOM-1 (`RF_Module:ESP32-S3-WROOM-1`) | `ESP32-S3` | Espressif Systems | Yes | No | 10d | 252.15 |
| `U2` | 1 | 6-Axis IMU (3D Accel + 3D Gyro, I2C `0x6A`, `INT1`/`INT2`) | LGA-14 3x2.5mm (`Package_LGA:LGA-14_3x2.5mm_P0.5mm_LayoutBorder3x4y`) | `LSM6DSLTR` | STMicroelectronics | Yes | No | 10d | 352.28 |
| `U3` | 1 | 1S LiPo CC/CV Charger (`227 mA` via 4.4k PROG, `STAT` -> GPIO) | SOT-23-5 (`Package_TO_SOT_SMD:SOT-23-5`) | `mcp73831t-2aci/ot` | Microchip | Yes | No | 10d | 86.41 |
| `U4` | 1 | 3.3V 600 mA LDO Regulator (`EN` gated by slide switch `SW1`) | SOT-23-5 (`Package_TO_SOT_SMD:SOT-23-5`) | `ap2112k-3.3trg1` | Diodes Inc. | Yes | No | 10d | 30.70 |
| `U5` | 1 | USB 2.0 + VBUS ESD Protection Array | SOT-23-6 (`Package_TO_SOT_SMD:SOT-23-6`) | `USBLC6-4SC6Y` | STMicroelectronics | Yes | **Yes** | **1d** | 34.55 |
| `Q1` | 1 | P-Channel MOSFET (USB/Battery Load-Sharing Ideal Path) | SOT-23-3 (`Package_TO_SOT_SMD:SOT-23`) | `DMP3099L-7` | Diodes Inc. | Yes | No | 10d | 40.92 |
| `D1` | 1 | 40V 0.5A Schottky Diode (VBUS Load-Share Bypass) | SOD-123 (`Diode_SMD:D_SOD-123`) | `MBR0540` | ON / Fairchild | Yes | **Yes** | **1d** | 11.90 |
| `D2, D3` | 2 | Charge (`CHG`) & Status/BLE (`STAT`) Indicator LEDs | 0603 (`LED_SMD:LED_0603_1608Metric`) | `19-21/W1D-ANPHY/3T` | Everlight | Yes | **Yes** | **1d** | 3.93 |
| `J1` | 1 | USB Type-C 16-Pin Receptacle (Top Mid/Edge Mount SMT) | USB-C 16P (`Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal` or verified 16P footprint) | `LC-USB-TYPEC-16PIN-CONNECTOR` | GCT / LC | Yes | **Yes** | **1d** | 74.54 |
| `J2` | 1 | 2-Pin JST-PH Right-Angle SMT Battery Header | JST-PH 2P (`Connector_JST:JST_PH_S2B-PH-SM4-TB_1x02-1MP_P2.00mm_Horizontal`) | `S2B-PH-SM4-TB (LF)(SN)` | JST | Yes | No | 10d | 60.91 |
| `SW1` | 1 | SPDT Slide Switch (System Power `LDO_EN` On/Off, Charger stays active on USB) | SMT/Side Slide (`Button_Switch_SMD:...` verified to datasheet) | `OS102011MS2QN1` | C&K | Yes | **Yes** | 10d* | 94.97 |
| `SW2..SW7` | 6 | Tactile Switches: Left (`SW2`), Right (`SW3`), Scroll/DPI (`SW4`), Recenter/Trigger (`SW5`), Boot (`SW6`), Reset (`SW7`) | 4.2x3.2mm SMT (`Button_Switch_SMD:SW_Push_1P1T_NO_CK_KMR2` / Alps SKRP verified) | `SKRPABE010` | Alps Alpine | Yes | No | 10d | 28.04 |
| `R1, R2` | 2 | `5.1 kOhm` 1% USB-C `CC1`/`CC2` Pulldowns | 0603 (`Resistor_SMD:R_0603_1608Metric`) | `RC0603FR-07 5K1L` | Yageo | Yes | No | 10d | 12.19 |
| `R3..R6` | 4 | `2.2 kOhm` 0.1%: `I2C_SDA`/`SCL` Pull-ups (`R3, R4`) + 2x Series `4.4 kOhm` `MCP73831 PROG` (`R5, R6` -> `227 mA`) | 0603 (`Resistor_SMD:R_0603_1608Metric`) | `ERA3AEB222V` | Panasonic | Yes | **Yes** | **1d** | 5.95 |
| `R7..R10` | 4 | `10 kOhm`: `ESP_EN` Pull-up (`R7`), `VBUS` Gate Pull-down (`R8`), `LDO_EN` Pull-down (`R9`), `IO0` Pull-up (`R10`) | 0603 (`Resistor_SMD:R_0603_1608Metric`) | `RS-03K103JT` | Viking | Yes | **Yes** | **1d** | 0.24 |
| `R11, R12` | 2 | `1.0 kOhm`: Charge LED (`R11`) & Status LED (`R12`) Current Limiters | 0603 (`Resistor_SMD:R_0603_1608Metric`) | `CR0603-FX-1001ELF` | Bourns | Yes | **Yes** | **1d** | 1.19 |
| `R13, R14` | 2 | `470 kOhm` 1%: Matched Battery Voltage ADC Divider (`~4.5 uA` quiescent) | 0603 (`Resistor_SMD:R_0603_1608Metric`) | `RC0603FR-10470KL` | Yageo | Yes | **Yes** | **1d** | 0.77 |
| `C1, C2` | 2 | `10 uF` 35V X5R: ESP32-S3 +3V3 Bulk (`C1`) & VBUS Input Bulk (`C2`) | 0603 (`Capacitor_SMD:C_0603_1608Metric`) | `GRM188R6YA106MA73D` | Murata | Yes | **Yes** | **1d** | 135.45 |
| `C3..C6` | 4 | `4.7 uF` 16V X5R: Charger `VBAT` (`C3`), Load-Share `VSYS` (`C4`), LDO Out (`C5`), LDO In (`C6`) | 0603 (`Capacitor_SMD:C_0603_1608Metric`) | `CL10A475KO8NNNC` | Samsung | Yes | **Yes** | **1d** | 123.81 |
| `C7..C14` | 8 | `100 nF` 50V X7R: `ESP32-S3` (`C7`), `ESP_EN` RC (`C8`), `LSM6DSL` `VDD`+`VDDIO` (`C9, C10`), `VBAT_ADC` filter (`C11`), User Button HW Debounce (`C12..C14`) | 0603 (`Capacitor_SMD:C_0603_1608Metric`) | `CC0603KRX7R9BB104` | Yageo | Yes | No | 10d | 17.08 |

*Off-board purchased assembly item (excluded from LionCircuits SMT BOM, modeled in `rea/spec.yaml` `purchased:` for 3D assembly & collision gates)*:
- `BT1`: Standard `602030` 1S LiPo pouch cell (`3.7 V`, `500 mAh`, `30.0 x 20.0 x 6.0 mm`, built-in PCM + 2-pin JST-PH 2.0 mm plug).

---

## 4. Cloned & KiCad-10-Upgraded Reference Provenance Matrix

| Reference ID | Git URL & Commit | License / Legal Status | Functional Blocks Covered | Adaptation to `air-mouse-18-nov` |
|---|---|---|---|---|
| `rea-hardware` | `https://github.com/CopperPilot/rea-hardware.git` @ `e3793f00` | MIT (`adoptable_workflow`) | `spec.yaml`, `lioncircuits.yaml`, `lion.py`, CAD/video/gates | Drives contract, deterministic 17-gate verification, 2x1 LC panelization, STEP/STL collision & build video |
| `atomic14-basic-esp32s3-dev-board` | `https://github.com/atomic14/basic-esp32s3-dev-board.git` @ `7b4804ac` | MIT (`adoptable`) | `ESP32-S3-WROOM-1`, native USB-C (`IO19`/`IO20`), 5.1k CC, EN/IO0 buttons, LEDs | Primary schematic & antenna-edge keepout oracle; adapted LDO to `AP2112K-3.3` for battery dropout |
| `heypcb-esp32-s3-devkit` | `https://github.com/HeyPCB/esp32-s3-devkit.git` @ `4b01b335` | MIT (`adoptable`) | USB-C 16P + `USBLC6` ESD protection + RC switch debounce | Primary oracle for `USBLC6-4SC6Y` USB D+/D-/VBUS clamping and tactile switch RC filtering |
| `gabouin-perdican` | `https://github.com/Gabouin/perdican.git` @ `b11cc6e8` | MIT (`adoptable`) | `LSM6DS3`/`LSM6DSL` LGA-14 3.3V I2C (`0x6A`), `INT1`/`INT2`, decoupling | Primary oracle for 6-axis IMU wiring; uses `LSM6DSLTR` (pin-identical LGA-14, in stock on LC) + `2.2k` pull-ups |
| `haiha-ux-pcb-esp32s3-epaper` & `usb-c-lipo-charger` & `robertengineerr-ereader` | `e416b79c`, `f930415e`, `a6359536` | `UNSPECIFIED` (`license_blocked_inspect_only`) | Cross-check only (never copied): `MCP73831` + P-FET/Schottky load share + `LDO_EN` switch + `VBAT` divider | Synthesized clean from Microchip `MCP73831` (DS20001984H) & Diodes `AP2112` datasheets |
