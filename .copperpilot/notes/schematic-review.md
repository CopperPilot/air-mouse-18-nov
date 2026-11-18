# Schematic Review: Wireless Handheld AirMouse (`air-mouse-18-nov` Rev 1.0)

## Summary
The schematic captures a 2-layer top-only SMT BLE 5.0 + USB 2.0 Full-Speed HID handheld AirMouse wand powered by USB-C 5 V and a 500 mAh `602030` 1S LiPo cell (`MCP73831T-2ACI/OT` charger + `DMP3099L-7`/`MBR0540` automatic load-sharing + `PCM12SMTR` LDO-enable slide switch + `AP2112K-3.3TRG1` 600 mA LDO), with an `ESP32-S3-WROOM-1` MCU, `LSM6DSLTR` 6-axis IMU (`0x6A`), 4 ergonomic tactile buttons, 2 service tactile buttons, and 2 status LEDs. KiCad 10.0.3 ERC passes with **0 errors, 0 warnings** (`validate_schematic_layout`: **0 violations**). One hot-plug capacitance issue (`14.7 uF > 10.0 uF` USB 2.0 `C_PB` limit) was identified during capture and resolved by assigning `C4` + `C6` (`4.7 uF + 4.7 uF = 9.4 uF`) to `VBUS` and moving `C2` (`10 uF`) to `VSYS`.

Count of remaining open errors/risks: **0 critical, 0 high, 0 medium, 2 informational/assumptions**.

## Resolved Findings (Fixed Before Promotion)

| ID | Location | Classification / Severity | Mechanism & Resolution |
|---|---|---|---|
| `SCH-USB-001` | `J1` / `U5` / `U3` (`VBUS`) | `ERROR` / `MEDIUM` (Fixed) | USB 2.0 Section 7.2.4.1 limits direct `VBUS` bypass capacitance `C_PB <= 10 uF` to bound hot-plug inrush droop. Swapped `C2` (`10 uF`) onto `VSYS` (isolated behind `D1` Schottky) and placed `C6` (`4.7 uF`) + `C4` (`4.7 uF`) = `9.4 uF` nominal (`~5.2 uF` effective at 5 V DC bias) on `VBUS`. |
| `SCH-IMU-001` | `U2.1` (`SDO/SA0`), `U2.2` (`SDX`) | `CONVENTION` / `LOW` (Fixed) | In `LSM6DSL` Mode 1 (`CS = +3V3`), `SDO/SA0` operates as the `SA0` I2C address LSB input and `SDX` is disabled. Updated pin electrical type to `input` on `U2` to reflect Mode 1 and clear ERC `pin_to_pin` warnings against `GND` `PWR_FLAG`. |

## Omission Sweep & Worst-Case Verification

| Check | Status | Verification Summary |
|---|---|---|
| USB-C CC Termination & ESD | Pass | Independent `5.1 kOhm` 1% pull-downs (`R1`, `R2`) on `CC1` and `CC2`; `J1` `A6/B6` and `A7/B7` bridged for flip-symmetry; `U5` (`USBLC6-4SC6Y`) rail-clamps `USB_DP`, `USB_DN`, and `VBUS`. |
| Load-Share Body Diode & Charger Current | Pass | `Q1` (`DMP3099L-7`) `Drain` (`pin 3`) on `VBAT` and `Source` (`pin 2`) on `VSYS`: intrinsic body diode (`D -> S`) reverse-biases when `VBUS` holds `VSYS ~ 4.65 V` and `G = 5.0 V`. `R5 + R6 = 4.4 kOhm` sets `I_CHG = 1000 / 4.4 = 227.3 mA` (`0.45C` for 500 mAh `602030`). |
| Regulator Stability & Thermal Margin | Pass | `U3` (`MCP73831`) has `4.7 uF` on `VDD` (`C4`) and `4.7 uF` on `VBAT` (`C3`, Microchip DS20001984H >= 4.7 uF). Peak `U3` dissipation at `5.25 V -> 3.0 V` pre-conditioning/CC start is `0.51 W` (`0.30 W` nominal at `3.8 V`), protected by `MCP73831` internal thermal regulation. `U4` (`AP2112K-3.3`) has `10 uF` (`C2`) at `VIN` and `4.7 uF` (`C5`) at `VOUT`; average active BLE dissipation `< 50 mW`. |
| MCU Reset, Boot & Straps | Pass | `U1.EN` has `R7 = 10k` + `C8 = 100nF` (`tau = 1.0 ms`) + `SW7`; `IO0` has `R10 = 10k` + `SW6`; strapping pins `IO3`, `IO45`, `IO46` left unpulled (`no_connect`) for 3.3 V SPI flash boot. |
| Off-State Domain Crossing (`VBAT_ADC`) | Informational (`ASSUMPTION`) | `R13/R14` (`470k/470k`) remains across `VBAT` (`4.2 V / 940 kOhm = 4.5 uA` quiescent drain, > 10 years shelf drain on 500 mAh). When `SW1` disables `+3V3`, max current through `R13` into `U1.IO1` clamp is `(4.2 - 0.3) / 470k = 8.3 uA` (`<< 2 mA` latchup limit). |
| Battery Connector Polarity (`J2`) | Informational (`ASSUMPTION`) | `J2` (`S2B-PH-SM4-TB`) follows standard Adafruit/SparkFun/IoT 1S LiPo convention (`Pin 1 = VBAT +`, `Pin 2 = GND -`). Silkscreen `+` / `-` markers will be placed adjacent to `J2` pads on `F.SilkS`; verify wire harness lead order before plugging cell. |

## Evidence Consulted
- Microchip `MCP73831/2` Datasheet (`DS20001984H`) & `AN1149` (USB/LiPo Load Sharing)
- Diodes Inc `AP2112` Datasheet & `DMP3099L-7` Datasheet
- STMicroelectronics `LSM6DSL` Datasheet (`DocID028475` Rev 7, Section 4.1 Mode 1 I2C) & `USBLC6-4SC6` Datasheet
- Espressif `ESP32-S3-WROOM-1` Datasheet & Hardware Design Guidelines
- USB-IF USB 2.0 Specification Section 7.2.4.1 & USB Type-C Specification (Sink `Rd = 5.1 kOhm`)
