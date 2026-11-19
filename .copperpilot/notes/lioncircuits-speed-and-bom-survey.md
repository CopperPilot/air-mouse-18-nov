# LionCircuits Live Speed, BOM Flash-Stock & Product Optimization Survey (`PID 256779`)

## 1. Executive Summary & Core Findings

Live inspection of our uploaded project (`air-mouse-18-nov`, **`PID 256779`**, Billing Account `5000023070`, shipping to **Sector 1, HSR Layout, Bengaluru `560102`**), LionCircuits' quoting/scheduling state (`quote_timing`), and LionCircuits' live parts catalog API (`lioncircuits.com/api/search`, `lead_time == 1` `"Ships in 1 day"` / `isLcPart == true`) established the exact end-to-end physics of getting assembled boards as fast as possible:

1. **PCB & Assembly Architecture Already Hits LionCircuits' Fastest Constraints**:
   - **2 Layers (`1.6 mm` FR4, `1 oz` Cu, `>= 8 mil / 0.2032 mm` track/space, `0.40/0.75 mm` vias)**: Eligible for LionCircuits' fastest **`Flash (2–3 working days)`** tier (`1–2 working days` before daily cutoff; `Flash` is restricted strictly to **2-layer FR4 + ENIG + <= 2 oz Cu**, up to `70` boards).
   - **Single-Layer Top-Only SMT (`assembled_sides = 1`, `46` placements, `0` bottom parts, `0` THT parts)**: Qualifies for LionCircuits' fastest **`4–5 working days`** automatic SMT assembly tier (`assembly_base_days = 4` for `2–4` PCBAs; `5–6 working days` for `5–9` PCBAs).
   - **Direct `Single PCB` Framing (`100.00 x 34.00 mm`)**: Accepted without `Panel by LC`, avoiding `+2–3 working days` and `+₹17,912` in panelization overhead.

2. **Why Full-Turnkey PCBA Caps Out at `14–15 Working Days` (`9 Dec` Dispatch) Even With Flash Fab & 1-Day LC Parts**:
   - LionCircuits' live scheduling formula is:
     $$\text{Total Mfg Lead Time} = \max\big(\text{PCB Fab Days},\ \text{BOM Sourcing Days}\big) + \text{SMT Assembly Days}$$
   - Under **Full Turnkey** (and **Partial Turnkey**), LionCircuits sets **`procurement_days = 10` (`10–11 working days`)**—**even when we restricted LionCircuits sourcing strictly to the 10 `"Ships in 1 day"` (`isLcPart = true`) warehouse BOM lines** (`104308` live portal verification).
   - Consequently, under Full Turnkey:
     - `Flash 2–3d Fab` (`₹13,570`) + `10–11d Sourcing` + `4–5d Assembly (2u)` = `max(2, 10) + 4` = **`14–15 working days` (`9 Dec` dispatch)** — **`₹29,003` incl. GST**.
     - `Custom 8–9d ENIG Fab` (`₹3,884`) + `10–11d Sourcing` + `4–5d Assembly (2u)` = `max(8, 10) + 4` = **`14–15 working days` (`9 Dec` dispatch)** — **`₹17,519` incl. GST** *(currently in cart)*.
     - `Make in India 5–6d HASL Fab` (`₹1,027`, `₹0` NRE) + `10–11d Sourcing` + `4–5d Assembly (2u)` = `max(5, 10) + 4` = **`14–15 working days` (`9 Dec` dispatch)** — **`₹14,148` incl. GST** *(same fastest `9 Dec` turnkey date, `₹3,371` cheaper than Custom ENIG and `₹14,855` cheaper than Flash!)*.

3. **Live Catalog Survey of `"Ships in 1 day"` (`isLcPart = true`) Components**:
   - **10 of our 20 BOM lines** are already `"Ships in 1 day"` in LionCircuits' Bengaluru warehouse (`J1` USB-C 16P, `U5` `USBLC6-4SC6Y`, `D1` `MBR0540`, `D2/D3` LEDs, `10uF`, `4.7uF`, `2.2k`, `10k`, `1k`, `470k`).
   - **1 additional active line (`Q1` P-FET)** has a drop-in SOT-23 `"Ships in 1 day"` upgrade: **`PMV48XPA2R`** (Nexperia 20V 4A 68 mOhm P-FET, `lead_time = 1d`, `₹14.28` vs `DMP3099L-7` `10d`, `₹40.92`).
   - **Zero `"Ships in 1 day"` (`lead_time = 1d`) stock exists anywhere in LionCircuits' catalog** for:
     - **Any 6-axis IMU, accelerometer, or gyroscope** (`LSM6DSLTR`, `LSM6DS3TR-C`, `BMI270`, `MPU-6500`, `LIS3DHTR`, `ADXL343` are all `10d` distributor stock).
     - **Any 1S LiPo charger IC** (`MCP73831`, `BQ24040`, `BQ24078` are all `10d`).
     - **Any SMT tactile or slide switch** (`KMR211NGLFS`, `SKRPABE010`, `PTS647`, `PCM12SMTR`, `OS102011MS2QN1` are all `10d`).
     - **Any 3.3V low-dropout LiPo-compatible LDO with Enable** (`UA78M33CDCYR` is `1d` SOT-223, but has a `~1.8V` dropout requiring `>= 5.1V` input—unusable from a `3.7V` 1S LiPo).
     - **Any native-USB ESP32-S3 module** (only classic `ESP32-WROOM-32E-N16` at `₹408.17` and `ESP32-WROOM-32D` at `₹509.58` are `1d`, which lack native USB D+/D- HID and require a larger module keepout).

---

## 2. Live Stage-by-Stage LionCircuits Speed & Cost Breakdown (`PID 256779`)

### 2.1 Stage Timelines & Pricing on `order.lioncircuits.com` (Start Date: `19 Nov 2026`)

| Pipeline Stage | Tier / Option | Working Days | Est. Completion (from 19 Nov) | Pre-GST Cost (`PID 256779`) | Constraints / Notes |
|---|---|---:|---|---:|---|
| **1. PCB Fabrication** *(5 PCBs, 100x34 mm, Single PCB)* | **Flash** | **`2–3w days`** (`1–2d` pre-cutoff) | **`23 Nov 2026`** | `₹13,570.00` | **2-Layer FR4 + ENIG + <=1–2 oz Cu only** (max 70 units) |
| | **Super Rush** | `3–4w days` | `24 Nov 2026` | `₹9,130.00` | 2L/4L FR4, 1 oz Cu, ENIG or MII HASL |
| | **Rush** | `4–5w days` | `25 Nov 2026` | `₹4,689.00` | 2L/4L/6L, Lead-Free HASL or ENIG |
| | **Make in India (Standard)** | **`5–6w days`** | **`26 Nov 2026`** | **`₹1,027.00`** | Locked `1.6 mm`, `1 oz` Cu, HASL, Green, **`₹0` NRE** |
| | **Custom (ENIG)** | `8–9w days` | `01 Dec 2026` | `₹3,884.00` | `₹336.80 x 5 + ₹2,200` NRE |
| **2. BOM Acquisition** *(runs in parallel w/ Fab)* | **Full Turnkey (LC sources 20/20)** | **`10–11w days`** | `02–03 Dec 2026` | `₹5,368.73` (2u) / `₹8,061.38` (5u) | Fixed `procurement_days = 10` on PCBA portal |
| | **Partial Turnkey** | `10–11w days` + Kit wait | After kit arrives | `₹1,384.27` (10 LC lines, 5u) | Still `10–11d` for LC lines + unconfirmed kit gate |
| | **Consigned (Kit) Assembly** | **`0d` on LC** (`1–2d` local BLR kit) | **`20–21 Nov 2026`** (parallel w/ Flash Fab!) | **`₹0.00`** to LC (`~₹2,200` local kit) | Buy 10 lines via LC `Buy Components` (`1d`) + 10 lines via Robu/Element14 BLR (`1–2d`) |
| **3. Top-Only SMT Assembly** *(sequential after max(1, 2))* | **2–4 PCBAs (MOQ 2, Top-only)** | **`4–5w days`** | `+4–5w days` | **`₹5,340.00`** | `₹3,500` Eng/Framed Stencil + `₹1,840` (`46` placements x 2) |
| | **5–9 PCBAs (Top-only)** | `5–6w days` | `+5–6w days` | `₹7,180.00` | `₹3,500` Eng/Framed Stencil + `₹3,680` (`46` placements x 5) |
| **4. HSR Layout Shipping** *(Bengaluru 560102)* | **Premium (`DTDC Plus`)** | **`1–2w days`** | Next business day in BLR | **`₹300.00`** | Fastest intra-Bengaluru courier |
| | **Standard (`DTDC Standard`)** | `2–3w days` | `+2–3w days` | `₹0.00` | Free ground shipping |

---

## 3. End-to-End Order Comparison & Speed-Up Proposals

| Option / Proposal | Fab Tier | BOM Sourcing | Assembly | HSR Shipping | Mfg Lead Time (Est. Dispatch) | Door-to-Door HSR Timeline | Total Cost (Incl. 18% GST) | Speed Gain vs Baseline |
|---|---|---|---|---|---|---|---|---|
| **Baseline (Currently in Cart)** — *2 PCBAs, ENIG Full Turnkey* | Custom ENIG (`8–9d`) | LC Full Turnkey (`10–11d`) | LC Top SMT (`4–5d`, 2u) | DTDC Plus (`1–2d`) | `14–15w days` (**`9 Dec`**) | **`15–17 working days`** (`10–11 Dec`) | **`₹17,519`** | Baseline |
| **Reference Check: Flash Full-Turnkey (2 PCBAs)** *(Why NOT to pay Flash on Full Turnkey)* | Flash ENIG (`2–3d`) | LC Full Turnkey (`10–11d`) | LC Top SMT (`4–5d`, 2u) | DTDC Plus (`1–2d`) | `14–15w days` (**`9 Dec`**) | **`15–17 working days`** (`10–11 Dec`) | `₹29,003` (`₹34,351` for 5u) | **`0 days faster`** (`+₹11,484` wasted on idle PCBs) |
| **Proposal A (Fastest Factory-Assembled PCBA via LC)** — *Flash 2–3d + Consigned BLR Kit (2 PCBAs)* | **Flash ENIG (`2–3d`)** | **Consigned Kit** (`1–2d` parallel in BLR: LC `Buy Components` + Robu/Element14) | **LC Top SMT (`4–5d`, 2u)** | DTDC Plus (`1–2d`) | **`6–7w days`** (**`~27–30 Nov`**) | **`7–9 working days`** (`~28 Nov–1 Dec`) | **`₹22,668` to LC** (`+ ~₹2,200` kit = **`~₹24,900`**) | **Saves `8 working days` (~1.5 weeks faster!)** |
| **Proposal B (Absolute Fastest Working Hardware)** — *Flash 2–3d Bare PCBs + Framed Stencil + HSR Bench Reflow* | **Flash ENIG (`2–3d`)** | `1–2d` parallel to HSR office | Same-day hotplate/oven reflow in HSR (`0.5d`, Top-only!) | DTDC Plus (`1–2d`) | **`2–3w days`** (**`23 Nov`**) | **`3.5–5 working days`** (`~24–26 Nov` working board!) | **`₹16,367` to LC** (`+ ~₹2,500` stencil/kit = **`~₹18,900`**) | **Saves `11–12 working days` (~2.5 weeks faster!)** |
| **Proposal C (Optimized Hands-Off Full-Turnkey)** — *Make in India 5–6d HASL + BOM Cost/Stock Trim (2 PCBAs)* | **Make in India HASL (`5–6d`)** | LC Full Turnkey (`10–11d`) | LC Top SMT (`4–5d`, 2u) | DTDC Plus (`1–2d`) | `14–15w days` (**`9 Dec`**) | **`15–17 working days`** (`10–11 Dec`) | **`₹14,148`** (`~₹13,100` w/ BOM trim) | Same fastest Full-Turnkey date, **saves `₹3,371–₹4,400`** |

---

## 4. Per-Line BOM Audit & Candidate Redesign Substitutions (`20 Lines`, `46 Placements`)

| # | Designators | Function / Value | Current MPN | LC Stock Type | Lead Time | Line Total (2u, Pre-GST) | Candidate Redesign / Substitution & Impact |
|---:|---|---|---|---|---:|---:|---|
| 1 | `C1, C2` | `10uF` 0603 X5R | `GRM188R6YA106MA73D` | **LC In-House (`isLcPart`)** | **`1d`** | `₹541.78` | Keep (`1d` in-house; note 5u pack drops unit price to `₹8.93` -> `₹107.22`) |
| 2 | `C3, C4, C5, C6` | `4.7uF` 0603 X5R | `CL10A475KO8NNNC` | **LC In-House (`isLcPart`)** | **`1d`** | `₹990.46` | Keep (`1d` in-house) |
| 3 | `D1` | `40V 0.5A` Schottky | `MBR0540` | **LC In-House (`isLcPart`)** | **`1d`** | `₹107.10` | Keep (`1d` in-house SOD-123) |
| 4 | `D2, D3` | White 0603 LEDs | `19-21/W1D-ANPHY/3T` | **LC In-House (`isLcPart`)** | **`1d`** | `₹102.10` | Keep (`1d` in-house) |
| 5 | `J1` | USB-C 16P SMT | `LC-USB-TYPEC-16PIN-CONNECTOR` | **LC In-House (`isLcPart`)** | **`1d`** | `₹149.08` | Keep (`1d` LC house USB-C part) |
| 6 | `R7, R8, R9, R10` | `10k` 0603 | `RS-03K103JT` | **LC In-House (`isLcPart`)** | **`1d`** | `₹100.20` | Keep (`1d` in-house, ₹100 line floor) |
| 7 | `R11, R12` | `1k` 0603 | `CR0603-FX-1001ELF` | **LC In-House (`isLcPart`)** | **`1d`** | `₹101.15` | Keep (`1d` in-house) |
| 8 | `R13, R14` | `470k` 0603 | `RC0603FR-10470KL` | **LC In-House (`isLcPart`)** | **`1d`** | `₹100.55` | Keep (`1d` in-house) |
| 9 | `R3, R4, R5, R6` | `2.2k` 0603 | `ERA3AEB222V` | **LC In-House (`isLcPart`)** | **`1d`** | `₹101.14` | Keep (`1d` in-house) |
| 10 | `U5` | USB 2.0 ESD Array | `USBLC6-4SC6Y` | **LC In-House (`isLcPart`)** | **`1d`** | `₹103.64` | Keep (`1d` in-house SOT-23-6) |
| 11 | `Q1` | Load-Share P-FET | `DMP3099L-7` | Distributor | `10d` | `₹122.77` | **Upgrade available**: **`PMV48XPA2R`** (Nexperia 20V 4A 68mOhm SOT-23, **`1d` LC In-House**, `₹14.28`/ea) — drop-in SOT-23 pinout (`G=1, S=2, D=3`). |
| 12 | `C7..C14` | `100nF` 0603 X7R | `CC0603KRX7R9BB104` | Distributor | `10d` | `₹104.72` | No `1d` 100nF 0603 in LC API; ubiquitous same-day part in Bengaluru for Proposal A/B. |
| 13 | `R1, R2` | `5.1k` 0603 CC Rd | `RC0603FR-07 5K1L` | Distributor | `10d` | `₹109.67` | **Optional 1-day synthesis**: `RS-03K561JT` (`560R`, `1d`) + `ERA3AEB222V` (`2x 2.2k`, `1d`) = `4.96k` (within USB-C `5.1k ±10%` `[4.59k..5.61k]` spec!), or local `5.1k` for Proposal A/B. |
| 14 | `J2` | 2P JST-PH SMT | `S2B-PH-SM4-TB (LF)(SN)` | Distributor | `10d` | `₹121.82` | Only THT `B02B-XASK-1` (`2.5mm` XH) is `1d` (breaks top-only SMT). Keep `S2B-PH-SM4-TB` (readily stocked locally at Robu/SP Road). |
| 15 | `SW1` | Side Slide Switch | `PCM12SMTR` | Distributor | `10d` | `₹317.09` | Zero `1d` slide switches on LC. Can swap to `OS102011MS2QN1` (`₹94.97`) or standard `MSK12C02` SMD slide switch for local Bengaluru kitting. |
| 16 | `SW2..SW7` | 6x Tactile Switches | `KMR211NGLFS` | Distributor | `10d` | `₹688.92` | Zero `1d` tact switches on LC. **Cost/sourcing upgrade**: **`SKRPABE010`** (`₹6.74`/ea vs `₹57.41`/ea — saves `~₹580` on turnkey and easier to source/reflow locally!). |
| 17 | `U1` | BLE + USB HID MCU | `ESP32-S3` (`WROOM-1`) | Distributor | `10d` | `₹506.35` | `ESP32-WROOM-32E-N16` (`₹408.17`) is **`1d` LC In-House**, **but** loses native USB HID (`IO19/20`), making wired USB impossible without a UART bridge (no `1d` USB-UART IC exists on LC). Keep `ESP32-S3-WROOM-1` (stocked 1–2d in India via Robu/Evelta). |
| 18 | `U2` | 6-Axis Accel+Gyro | `LSM6DSLTR` | Distributor | `10d` | `₹704.57` | Zero `1d` IMUs/accelerometers on LC. **Cost/sourcing option**: **`LSM6DS3TR-C`** (`₹181.56`/ea vs `₹352.28`/ea — saves `₹341` for 2u, pin-for-pin LGA-14 compatible, widely stocked in India!). |
| 19 | `U3` | 1S LiPo Charger | `mcp73831t-2aci/ot` | Distributor | `10d` | `₹172.81` | Zero `1d` LiPo chargers on LC. `MCP73831T-2ACI/OT` is ubiquitous same-day/1-day in Bengaluru. |
| 20 | `U4` | 3.3V 600mA LDO | `ap2112k-3.3trg1` | Distributor | `10d` | `₹122.81` | Only `1d` 3.3V LDO on LC is `UA78M33CDCYR` (`~1.8V` dropout — fails on `3.7V` LiPo!). Keep `AP2112K-3.3TRG1` (stocked 1–2d in Bengaluru). |

---

## 5. Actionable Recommendations

1. **If "Fastest Factory-Assembled PCBA by LionCircuits" (`7–9 working days` to HSR Layout) is the goal -> Choose Proposal A (`Flash 2–3d ENIG + Consigned Kit`, `2` PCBAs)**:
   - Optionally apply the **Fast-Kit BOM Polish** (`Q1` -> `1d` `PMV48XPA2R`, `U2` -> `LSM6DS3TR-C`, `SW2..SW7` -> `SKRPABE010`) so 11 lines ship in `1 day` from LionCircuits' own `Buy Components` store and the remaining 9 standard lines arrive in `1–2 days` from Bengaluru/Indian stockists while the `2–3d` Flash PCBs fabricate in parallel.
2. **If "Fastest Working Prototype in HSR Layout" (`3.5–5 working days`, by `~24–26 Nov`) is the goal -> Choose Proposal B (`Flash 2–3d Bare ENIG PCBs + Stencil`, `₹16,367` incl. GST)**:
   - Leverage our 100% single-sided Top SMT layout for a 1-pass hotplate/oven reflow in HSR Layout the day the `2–3d` Flash PCBs arrive.
3. **If "100% Hands-Off LionCircuits Full Turnkey" (`15–17 working days`, `10–11 Dec` in HSR) is preferred -> Choose Proposal C (`Make in India 5–6d HASL` + BOM Trim)**:
   - Keeps the exact same `9 Dec` dispatch date as `Flash` Full-Turnkey while cutting your cart total from **`₹17,519` down to `~₹13,100–₹14,148` incl. GST** (or keep your current `₹17,519` ENIG cart item untouched).
