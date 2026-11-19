# LionCircuits Live Portal Quote, Lead-Time & Product Optimization Summary (`PID 256779`)

## 1. Live Portal Verification (`order.lioncircuits.com/projectdetails/256779`)
- **Project**: `air-mouse-18-nov` (`PID 256779`, Billing ID `5000023070`)
- **Shipping Destination**: CopperPilot Private Limited, Sector 1, HSR Layout, Bengaluru, Karnataka `560102`
- **Gerber / Outline Parse**: `100.00 x 34.00 mm`, 2 Layers, `1.6 mm` FR4-TG135, `1 oz` Cu, Top-side SMT only — **accepted directly as `Single PCB`** (no forced `Panel by LC` surcharge; `Single PCB` saves `₹17,912` and `2 working days` over `Panel by LC`). Also generated a 2x1 mouse-bite panel (`100.0 x 87.0 mm`, `fab/air-mouse-18-nov-panel-gerbers.zip`) passing `preflight` with 0 errors/warnings.
- **BOM & CPL Match**: `46 / 46` placements matched across `20 / 20` BOM lines (`0 Needs review`, `0 Out of stock`, `0 DNP`).

---

## 2. Key Lead-Time & Cost Discovery (Bengaluru HSR Layout Delivery)

Live testing across **Flash (`2–3d`)**, **Standard (`5–6d`)**, **Full Turnkey**, **Partial Turnkey (1-day `isLcPart` lines only)**, and **Consigned Kit** uncovered two critical LionCircuits scheduling rules:

1. **Parallel Fab vs Component Sourcing Bottleneck**:
   - Under **Full Turnkey** (and **Partial Turnkey**, even when restricted to the 10 `isLcPart=True` lines), LionCircuits applies a **`10–11 working day` component sourcing window** that runs **in parallel** with PCB fabrication, followed by `4–5d` (2 PCBAs) or `5–6d` (5 PCBAs) SMT assembly.
   - Because `max(2–3d Flash Fab, 10–11d Sourcing) = 10–11d`, **Standard `5–6d` Fab (`₹1,027`) and Flash `2–3d` Fab (`₹13,570`) share the exact same `10 Dec` (`15–16 working day`) Full-Turnkey dispatch date**—saving **`₹14,800` incl. GST** with zero schedule penalty if LionCircuits sources the BOM.
2. **True Fastest Path to HSR Layout (`6–8 Working Days` Total)**:
   - Selecting **Flash `2–3d` ENIG Fab + Consigned (Kit) Assembly** eliminates the `10–11d` sourcing queue completely: `2–3d` Flash Fab + `4–5d` Assembly (2 PCBAs) or `5–6d` Assembly (5 PCBAs) = **`6–8 working days` to dispatch**, plus **`1–2 working days` (`₹300` Premium Bengaluru courier)** while sourcing the ESP32-S3, LSM6DSL, MCP73831, switches, and 0603 passives locally in Bengaluru (SP Road / Robu / Evelta 1–2 day delivery) in parallel with PCB fab.
   - For **Bare Flash PCBs** (hand/stencil reflow in-house in HSR Layout), **Flash `2–3d` ENIG Fab + `1–2d` Premium Courier** delivers bare boards in **`3–5 working days`** (`₹13,570 + ₹300 + 18% GST = ₹16,367`).

---

## 3. Live Configuration Comparison Matrix (`PID 256779`, Incl. 18% GST)

| Configuration | Qty | PCB Fab (Pre-GST) | SMT Assembly (Pre-GST) | Components (Pre-GST) | Shipping to HSR Layout | Total (Incl. 18% GST) | Mfg Lead Time (Est. Dispatch) | Door-to-Door HSR Layout |
|---|---|---|---|---|---|---|---|---|
| **A. Flash Full-Turnkey (5 PCBAs, Premium Ship)** | 5 PCBAs / 5 PCBs | `₹13,570.00` (ENIG Flash `2–3d`) | `₹7,180.00` (`5–6d`) | `₹8,061.38` (`10–11d`) | `₹300` (`1–2d` Premium) | **`₹34,351.00`** (`₹33,997` w/ Free Std) | `15–16 working days` (`10 Dec`) | **`16–18 working days`** |
| **B. Flash Full-Turnkey MOQ-2 (2 PCBAs, Premium Ship)** | 2 PCBAs / 5 PCBs | `₹13,570.00` (ENIG Flash `2–3d`) | `₹5,340.00` (`4–5d`) | `₹5,368.73` (`10–11d`) | `₹300` (`1–2d` Premium) | **`₹29,003.00`** (`₹28,649` w/ Free Std) | `14–15 working days` (`9 Dec`) | **`15–17 working days`** |
| **C. Fastest PCBA: Flash + Consigned Kit (2 or 5 PCBAs)** | 2 / 5 PCBAs (5 PCBs) | `₹13,570.00` (ENIG Flash `2–3d`) | `₹5,340` (`4–5d`) / `₹7,180` (`5–6d`) | `₹0` (Kitted locally in BLR in `1–2d`) | `₹300` (`1–2d` Premium) | **`₹22,668` (2u) / `₹24,839` (5u)** | **`6–7d` (2u) / `7–8d` (5u)** | **`7–10 working days`** |
| **D. Best-Value Full-Turnkey (5 PCBAs, Standard Fab)** | 5 PCBAs / 5 PCBs | `₹1,027.00` (HASL Std `5–6d`) | `₹7,180.00` (`5–6d`) | `₹8,061.38` (`10–11d`) | `₹0` (`2–3d` Standard) | **`₹19,197.00`** | `15–16 working days` (`10 Dec`) | **`17–19 working days`** |
| **E. Fastest Bare Flash PCBs Only (In-House Reflow)** | 5 Bare PCBs | `₹13,570.00` (ENIG Flash `2–3d`) | Skipped (Reflow in HSR) | Sourced locally | `₹300` (`1–2d` Premium) | **`₹16,367.00`** | **`2–3 working days`** | **`3–5 working days`** |

---

## 4. Final Approved Configuration Saved in LionCircuits Cart (`order.lioncircuits.com/cart`)

- **Project in Cart**: `air-mouse-18-nov` (`PID 256779` · Billing ID `5000023070`, sole project in cart; payment intentionally not submitted)
- **PCB Fabrication**: `5` units (`100.00 x 34.00 mm`, 2-Layer `1.6 mm` FR4-TG135, `1 oz` Cu, **ENIG**, Green Mask, `Custom 8–9 working days` running in parallel with component sourcing) — **`₹3,884.00`** (`₹336.80 x 5 + ₹2,200 NRE`)
- **SMT Assembly**: `2` assembled PCBAs (Top-side Automatic Framed Assembly, `4–5 working days`) — **`₹5,340.00`** (`₹3,500 Engineering + ₹1,840 Assembly`)
- **Turnkey Components**: `20 / 20` matched BOM lines (`46` placements/board, `10–11 working days` sourcing) — **`₹5,368.73`**
- **Subtotal (Pre-Tax)**: **`₹14,592.73`** (`₹14,593` rounded)
- **GST (18%)**: **`₹2,626.37`** (`₹2,626`)
- **Delivery to Sector 1, HSR Layout, Bengaluru `560102`**: **Premium / DTDC Plus (`1–2 working days` after dispatch)** — **`₹300.00`**
- **Final Cart Total**: **`₹17,519.00`** (with an additional `₹194` coupon offer available at checkout)
- **Fastest Turnkey Schedule**: **`14–15 working days` to dispatch (`9 Dec 2026`) + `1–2 working days` local Bengaluru delivery (`10–11 Dec 2026` in hand)** — identical dispatch date to `Flash 2–3d` Full-Turnkey while saving **`₹11,484`**.
- **Cart Screenshot Artifact**: `./.copperpilot/fab/lioncircuits/shots/20261119-110111-shot.png`
