# DOHDS Filter: Engineering Design and Manufacturing Report

Doc no. DF-ER-001 · Rev A · 2026-12-06 · Designer: Kyle Miller · DOI [10.5281/zenodo.24918579](https://doi.org/10.5281/zenodo.24918579) · © 2026 Kyle Miller, licensed CC BY 4.0

> **Status: concept design.** No hardware exists. §4–§9 describe the design and manufacturing route **if Phase 0 passes**. Values marked *(est.)* are engineering estimates. Values marked *(verify)* need vendor data or measurement. Calculations are in `tools/spec_calcs.py` and `tools/pore_spread.py`, with their outputs alongside.

| Related document | Role |
|---|---|
| `WHITEPAPER.md` | Non-specialist summary and the case for the work |
| `PHASE0.md` | Bench test plan, rig, checkpoints, budget |
| Manufacturing guide v0.1 (1 Sep 2025, unpublished draft by the designer) | Original guide. §10 lists what this report changes |

---

## 1. Scope

This report covers the membrane, its ceramic carrier (the "tile"), the cassette that holds tiles, and the tile's interface to a pod. It also covers the manufacturing route, quality plan, qualification and risks. It does not cover the plant: seabed structure, risers, lift pumps, shore systems.

---

## 2. Requirements

| ID | Requirement | Value | Basis |
|---|---|---|---|
| R-01 | NaCl rejection, 32,000 mg/L, 55 bar, 5 °C | ≥ 99.5% (tile); ≥ 99.0% (Phase 0 disc) | Matches commercial seawater RO |
| R-02 | Water permeance at 5 °C | ≥ 3 L m⁻² h⁻¹ bar⁻¹ target; ≥ 1.5 minimum | Pod count (§8) |
| R-03 | Operating pressure across membrane | 55 bar | Energy vs output trade (§8) |
| R-04 | Maximum / proof pressure | 70 bar / 105 bar | Inside vented to 0 at 685 m; 1.5× proof |
| R-05 | Pressure cycles | ≥ 10,000 (0 ↔ 70 bar) | Deploy/retrieve plus pump trips over life *(est.)* |
| R-06 | Temperature | 2–8 °C in service; −5 to 40 °C storage and deck | Deep water; topside handling |
| R-07 | Cleaning chemistry | pH 3–10, no free chlorine | Alumina dissolves at high pH; chlorine oxidizes carbon *(verify)* |
| R-08 | Wetted materials on the permeate side | No copper. Alumina, carbon, Ti, 2507, EPDM, PTFE, PEEK only | Potable water; galvanic isolation |
| R-09 | Service | All tile service topside; tiles swap out individually | Design requirement: all maintenance topside |
| R-10 | Service interval | ≥ 2 years between tile changes *(target)* | Offshore vessel cost |
| R-11 | Bypass leakage (seals, edges) | Below the level that drops system rejection 0.1 points | R-01 |
| R-12 | Particle shedding into permeate | None detectable (TOC/turbidity) | Potable water |

---

## 3. Design basis

| Parameter | Value | Note |
|---|---|---|
| Depth | 685 m → 68.9 bar outside | 1,025 kg/m³ |
| Seawater osmotic pressure | about 27 bar | 35 g/L |
| Salt buildup factor at the face | 1.15 with sweep or spin | 1.3–1.5 without *(est.)* |
| Net driving pressure at 55 bar | 55 − 27 × 1.15 ≈ 24 bar | |
| Viscosity at 5 °C | 1.52 mPa·s (permeance × 0.66 vs 25 °C) | |
| Ideal lift energy | (ΔP − 1.7 bar) / 36 kWh/m³ → 1.48 at 55 bar | 1.7 bar comes from the seawater/fresh water density difference |
| Hydrated ion diameters | Na⁺ ≈ 0.72 nm, Cl⁻ ≈ 0.66 nm; water ≈ 0.28 nm | Literature values |

---

## 4. Membrane design

### 4.1 Rejection mechanism

Rejection is designed to be **by size**: a 0.7–0.8 nm pore mouth. Charge-based exclusion from carboxyl groups at the pore rims works in dilute salt but declines as salt concentration rises (Fornasiero 2008). So it is treated as a bonus, not as part of the design.

### 4.2 Pore-spread requirement

Every conformal coating subtracts the same thickness from every pore, so it keeps the absolute spread. Flow per pore goes roughly as d⁴, so the largest pores carry an outsized share of the water and of the salt leakage. `tools/pore_spread.py`:

| Final mean | Final spread (1 sd) | Rejection (model) |
|---|---|---|
| 0.8 nm | 0.20 nm | 84% |
| 0.8 nm | 0.10 nm | 97% |
| 0.8 nm | **0.07 nm** | **99.3%** |
| 0.7 nm | 0.10 nm | 99.6% |

Uniform coating alone, starting from the best commercial AAO (3 ± 0.3 nm), tops out at about 79%. **Design rule DR-1: the last narrowing step must reduce the spread, not just the mean.**

### 4.3 Thickness budget per pore wall (5 nm start)

| Step | Pore diameter | Per wall | Comment |
|---|---|---|---|
| ALD Al₂O₃ | 5.0 → 2.5 nm | 1.25 nm | About 11 cycles at about 0.11 nm per cycle |
| Carbon CVD | 2.5 → 1.5 nm | 0.50 nm | **Only about 1–2 graphene-like layers.** Wall quality depends on nucleation, not growth time |
| Self-sizing finish | 1.5 → 0.75 nm, mouth only | 0.38 nm | 0.5–2 µm deep at the feed face |

DR-2: the carbon step is an ultra-thin coating, not "growing nanotubes". Its control knobs are precursor dose and temperature, monitored by gas permeance after each run. Run time is not the control.

### 4.4 Self-sizing finish: candidates

| Option | Mechanism | Prior art | Phase 0 test |
|---|---|---|---|
| F1 Counter-diffusion | Precursor (e.g. TMA or TEOS) enters from the feed side, oxidant (H₂O/O₃) from the permeate side, and they react where they meet. Deposition stops when that pore closes | Gas-separation silica on porous supports | Yes |
| F2 Flow-through | Dilute reactive vapor or solution forced through under ΔP. The fastest-flowing (largest) pores receive the most deposit | Defect healing in zeolite membranes (largest defects shrink first) | Yes |
| F3 Fixed-size plugs | Seal mouths with species of set diameter (e.g. short sub-nm CNTs, molecular cages) | CNT porins; mouth-selective hybrid silica (defects to < 1.3 nm) | Later, if F1 and F2 fail |

### 4.5 Membrane specification

| Item | Value |
|---|---|
| AAO | 50 µm, ordered, 2–5 nm start (Phase 0 winner). Custom two-step anodized for production |
| ALD | Al₂O₃ (TMA/H₂O), 150–250 °C, long exposures (minutes) for 50 µm deep pores |
| Carbon | ≤ 600 °C, Ar/H₂ + C₃H₆ or C₂H₂, dose-limited |
| Finish | F1 or F2, recipe from Phase 0 |
| Rim treatment | Mild oxidation, ≤ 350 °C. Optional |
| Final mouth | 0.7–0.8 nm, spread ≤ 0.07 nm |
| Permeance, rejection | Per R-01 and R-02 |

---

## 5. Ceramic carrier design

### 5.1 Stack

| # | Layer | Material | Thickness | Property targets |
|---|---|---|---|---|
| 1 | Selective membrane | Carbon-lined AAO | 50 µm | Compression only |
| 2 | Seat layer | α-Al₂O₃, 0.1–0.2 µm pores | 20–40 µm | Ra ≤ 0.2 µm |
| 3 | Support plate | 99.5% α-Al₂O₃, 35–40% porosity, 1–3 µm pores | 2.0 mm | Flexural ≥ 40 MPa *(verify)* |
| 4 | Ribs | Dense 99.5% Al₂O₃ | 1.0–1.2 mm wide, 4 mm pitch, 6–10 mm deep | Flexural ≥ 300 MPa, E ≈ 370 GPa, CTE ≈ 8 ppm/K (typical) |
| 5 | Frame | Dense 99.5% Al₂O₃ | 4 mm land | Land flatness ≤ 20 µm, Ra ≤ 0.8 µm |

Layers 3–5 are co-fired as one part (graded: dense frame and ribs, porous field). Layer 2 is slip-coated and fired after that.

### 5.2 Structural checks (clamped plate, edge stress σ = 3pa²/4t²)

| Case | Result | Verdict |
|---|---|---|
| AAO 100 µm spanning 4 mm (v0.1 guide) at 55 bar | 1,650 MPa | **Fails.** AAO must be continuously supported |
| AAO spanning 1 mm | 103 MPa | Fails / marginal |
| AAO over 3 µm support pores at 70 bar | < 0.01 MPa | OK |
| Support plate 2 mm over 4 mm rib pitch, 55 / 70 bar | 4.1 / 5.2 MPa | OK, factor of safety about 8 at 70 bar vs 40 MPa |
| Support plate 1.5 mm, 70 bar | 9.3 MPa | OK, factor of safety about 4. Fallback if weight matters |

Rib and frame loads are in compression and are far below dense-alumina strength.

### 5.3 Hydraulic checks (Darcy, 5 °C)

| Flux | Seat layer ΔP | Support ΔP |
|---|---|---|
| 47 L m⁻² h⁻¹ (3 LMH/bar case) | 0.07 bar | 0.03 bar |
| 158 L m⁻² h⁻¹ (10 LMH/bar case) | 0.24 bar | 0.09 bar |

Carrier losses stay under 1% of the 55 bar across the membrane, even in the high-permeance case. Rib channel losses are smaller still.

### 5.4 Thermal and process-temperature limits

| Limit | Value | Consequence |
|---|---|---|
| AAO crystallization | Reported around 800–900 °C; risk of shrinkage and cracking | Nothing above about 750 °C once AAO is on the tile |
| AAO toughness | Reported to drop sharply after heat treatment | Minimize thermal history; test toughness after each heat step |
| Carbon in air | Oxidizes above about 400 °C | After step 6 (§6), nothing above 350 °C in air. No on-deck reglazing of tiles |
| Cu₂O under H₂ at CVD temperatures | Reduces to Cu metal | No copper on the tile |
| Edge seal | Must outlast the CVD step | Frit fired at about 700 °C, or a clamped graphite gasket (§5.5) |

### 5.5 Edge seal decision (open)

| Option | Process | For | Against |
|---|---|---|---|
| S-a Frit | Glass-ceramic softening 680–720 °C, fired about 700 °C, CVD ≤ 600 °C | Permanent, inorganic, no creep | Narrow temperature window; CTE match to AAO unknown |
| S-b Clamp + graphite gasket | Flexible graphite foil on the frame land, clamped through the frame | No heat; tile can be rebuilt | Creep of the gasket over years; clamp hardware per tile |
| S-c Pre-annealed AAO + higher-temperature frit | AAO stabilized first | Widest process window | Toughness loss *(verify)* |

Default: S-a, with S-b as the qualified fallback. Decide at the end of Phase 1 from cycle and leak tests.

### 5.6 Copper antifouling

Not on the tile. Cu₂O glass-ceramic glaze goes on separate guard parts: the pod body, cassette guards, and disc rims in layout B. Target release is 7–10 µg Cu/cm²/day, which stopped macrofouling in Atlantic and North Sea panel tests. Measure release per ISO 15181. The guards are reglazed on deck, away from tiles.

---

## 6. Manufacturing route

### 6.1 Process flow (per tile)

| # | Operation | Equipment | Key parameters | In-process check |
|---|---|---|---|---|
| 1 | Form green body (graded dense/porous) | Tape cast + laminate, or ceramic 3D print (DLP) for ribs | Pore former sized for 1–3 µm pores | Green density, dimensions |
| 2 | Co-fire | Box/tunnel kiln, air | 1,450–1,650 °C per feedstock | Shrinkage, warp ≤ 0.1 mm, porosity (Archimedes on witness) |
| 3 | Lap frame land | Lapping machine | Flatness ≤ 20 µm, Ra ≤ 0.8 µm | Flatness gauge |
| 4 | Seat layer | Slip coat + fire, about 1,200 °C *(est.)* | 20–40 µm | Bubble point of support + seat |
| 5 | AAO make (production) | Anodizing line: electropolish, 1st anodize, strip, 2nd anodize, detach, open barrier layer | Oxalic 40 V for about 40 nm pitch, or the grade chosen for small pores | SEM sample per batch; pore statistics from image analysis |
| 6 | AAO cut and place | Laser cut, vacuum pick-and-place | Cut 1 mm oversize onto the frame land | Visual, cracks |
| 7 | Edge seal | S-a: screen-print frit, fire about 700 °C. S-b: gasket + clamp | | He leak at the edge |
| 8 | Gas test G-1 | Pressure-decay jig | He, N₂ | Baseline permeance per tile |
| 9 | ALD | Batch ALD (large chamber, tiles racked) | About 11 cycles, long exposures | Witness-coupon ellipsometry; gas test |
| 10 | Carbon CVD | Tube or belt furnace, inert, ≤ 600 °C | Dose-limited | Gas test; Raman on witness |
| 11 | Self-sizing finish | Two-zone counter-diffusion fixture (F1) or flow-through rig (F2) | Phase 0 recipe | Gas test: SF₆ blocked, He/N₂ above Knudsen |
| 12 | Rim treatment | Ozone or H₂O₂, ≤ 350 °C | Optional | |
| 13 | Acceptance test | Hydraulic test bench, 32 g/L NaCl, 55 bar, chilled | R-01, R-02 | Pass/fail; data to the tile serial number |
| 14 | Cassette assembly | Clean bench | O-rings, PTFE backups, PEEK isolators | Cassette leak test at 70 bar |

### 6.2 Batch sizing for ALD *(est.)*

- **Cycle time:** each cycle needs long precursor exposures to reach 50 µm deep pores, about 2 minutes per half-cycle at 1 Torr for 10 nm pores and rising as the pores close. With purges, that's about 5–10 minutes per cycle, so 11 cycles take about 1–2 hours per batch.
- **Batch size:** a batch reactor holding about 1,000 tiles of 47 × 70 mm would produce about 10,000 tiles per day per reactor.

### 6.3 Scale

| | Layout A | Layout B |
|---|---|---|
| Tiles per pod | 480 | about 4,200 |
| Tiles for 10,800 pods | 5.2 M | 45 M |
| Tiles per day over a 3-year build | about 4,700 | about 41,000 |
| ALD reactors (about 10,000 tiles/day each) | 1 | 4–5 |
| AAO area made | about 12,600 m² active | about 178,000 m² active |

**Cost drivers, in likely order:** AAO production (anodizing area and the electricity it uses), ceramic forming and firing, finish-step throughput, then acceptance testing. A credible cost per m² needs Phase 1 yield data; none is given here.

### 6.4 Yield

Tile yield drives cost and is set by cracks (AAO), edge leaks, and finish-step spread. Phase 1 targets *(est.)*: ≥ 80% through step 13, rising to ≥ 95% in production. Failed tiles are scrapped before the cassette step (§7.2).

---

## 7. Quality plan

### 7.1 Control points

| Stage | Measurement | Frequency | Limit |
|---|---|---|---|
| Ceramic | Porosity, flexural strength (witness bars, 4-point bend) | Per kiln load | ≥ 40 MPa support, ≥ 300 MPa dense *(verify)* |
| Ceramic | Bubble point, support + seat | 100% | Set from first articles |
| AAO | Pore-size distribution (SEM image analysis) | Per anodize batch | sd/mean ≤ 10% |
| Post-seal | He leak at the edge | 100% | Set from first articles |
| After each coating step | Gas permeance He/N₂/SF₆ | 100% | Trend vs recipe window; reject outliers |
| Finish | Neutral-solute rejection (raffinose, sucrose, glucose) | Sample per batch | Pore-size cut-off on target |
| Final | NaCl rejection and permeance at 55 bar, 5 °C | 100% | R-01, R-02 |
| Final | Particle shedding (TOC, turbidity of first permeate) | Sample | R-12 |

### 7.2 Traceability

Each tile gets a laser-marked serial number on the frame. Records link to: ceramic kiln load, AAO batch, seal batch, ALD run, CVD run, finish run, and acceptance data. Statistical process control charts are kept on gas permeance after each step, which is the earliest predictor of final rejection.

---

## 8. Integration and performance

### 8.1 Pod layouts

| | A: outer wall | B: disc stack |
|---|---|---|
| Geometry | 24-sided prism, 20 rows of 47 × 70 mm tiles | 174 discs, 300 mm OD, 4 mm thick, 4 mm gap, on a hollow shaft |
| Active area | 1.16 m² | 16.5 m² |
| Sweep | Pod spin about 50 rpm, or close-gap blade | Stack spin 60–120 rpm |
| Drive | Open-loop seawater-hydraulic motor per pod | Same |
| Permeate exit | Quick-lock spigot (v0.1 Appendix E) | Hollow shaft + rotary seal + spigot |

### 8.2 Output (5 °C, salt buildup factor 1.15)

| Permeance | ΔP | A: m³/day/pod | B: m³/day/pod | Ideal lift energy, kWh/m³ |
|---|---|---|---|---|
| 1.5 | 55 bar | 0.66 | 9.4 | 1.48 |
| 3 | 45 bar | 0.77 | 10.9 | 1.20 |
| 3 | 55 bar | 1.32 | 18.8 | 1.48 |
| 3 | 67 bar | 1.98 | 28.1 | 1.81 |
| 10 | 55 bar | 4.40 | 62.5 | 1.48 |

B values are A × 14.2 (area ratio). Spin power for B with 10,800 pods: 0.3 MW at 60 rpm, 1.9 MW at 120 rpm, against about 15.6 MW of lift power at 54 MGD.

---

## 9. Qualification

| Level | Test | Pass |
|---|---|---|
| Q0 Disc (Phase 0) | Per `PHASE0.md` checkpoints G0–G4 | ≥ 99.0%, ≥ 1.5 LMH/bar, worst of 3 |
| Q1 Tile | Acceptance test, 105 bar proof, 10,000 cycles 0↔70 bar | ≥ 99.5%; drift < 0.2 points; no cracks (dye + SEM on samples) |
| Q1 Tile | 1,000 h at 55 bar, 5 °C, real seawater | Fouling trend; cleaning recovery ≥ 90% |
| Q1 Tile | 6-month soak in seawater; cleaning-chemical exposure at pH 3 and 10 | Al and Cu leach within limits; permeance and rejection hold |
| Q2 Cassette | 70 bar leak, dye-tracer bypass, rotation (B) | No detectable bypass |
| Q3 Pod in tank | 69 bar outside, chilled, 1,000 h | Output within 15% of §8.2; salt buildup factor ≤ 1.15 |
| Q4 Pod at sea | Test frame at depth, 6 months | Rejection, fouling, guard copper release, retrieval and service cycle |

---

## 10. Changes from the 2025 v0.1 guide

| v0.1 | This report | Why |
|---|---|---|
| Single 318 mm tile window per pod | Full pod face (A) or disc stack (B) | v0.1 area was about 1,000× too small |
| Cu₂O glaze over the seawater face of the tile | Glaze on guard parts only | A glaze is non-porous; firing conflicts with the carbon steps; H₂ reduces Cu₂O |
| AAO on posts 4–5 mm apart | AAO on a continuous porous support over 4 mm ribs | Stress would be 1,650 MPa vs about 5 MPa |
| Frit 450–520 °C, CVD 650–800 °C | Frit about 700 °C or graphite clamp, CVD ≤ 600 °C | Old order melts the seal; AAO crystallization limit |
| CNT growth by catalyst inside 10–300 nm pores (Route A) | ALD + thin carbon lining + self-sizing finish | Catalyst-grown tubes leave gaps around them; the spread rule needs a sizing step |
| 70 bar acceptance | 55 bar operating, 70 max, 105 proof | Operating point set by the energy trade-off |

---

## 11. Risk register

| # | Failure mode | Effect | Cause | Detection | Mitigation |
|---|---|---|---|---|---|
| 1 | Pore spread too wide | Low rejection | Finish not self-sizing enough | Gas test, neutral solutes | F1/F2/F3 options; stop rules in Phase 0 |
| 2 | Cracked AAO | Salt bypass | Handling, thermal stress, pressure cycling | He leak, rejection drop | Continuous support; compression-only loading; thermal-budget limits |
| 3 | Edge-seal leak | Salt bypass | Frit CTE mismatch, gasket creep | He leak, dye tracer | S-a/S-b qualification; 100% leak test |
| 4 | AAO hydration or dissolution | Pore closure or opening over months | Water attack on alumina | Permeance trend, Al in permeate | Carbon lining; pH limits; Q1 soak |
| 5 | Carbon oxidation | Pore growth, rejection loss | Chlorine, ozone, deck heating | Rejection trend | No chlorine; no heat on tiles topside |
| 6 | Biofouling on the face | Flux loss | No copper on the active face | Flux trend | Spin or sweep; guard copper; topside cleaning |
| 7 | Low permeance | More pods per MGD | Disordered carbon walls | Q0 data | Accept as a durable membrane; resize the plant |
| 8 | Rotary seal leak (B) | Seawater into permeate | Wear at depth | Conductivity of each pod's outlet | Double seal with a monitored cavity; A as fallback |
| 9 | Tile yield | Cost | Any of the above | Process control | Gas tests after every step to reject early |

---

## 12. Open decisions

1. Layout A or B for the first pilot pod. Recommendation: build A first for simplicity, design toward B for production.
2. Edge seal S-a vs S-b. Decide at the end of Phase 1.
3. Make or buy AAO for Phase 1 tiles. Depends on whether any commercial grade meets sd/mean ≤ 10% at ≤ 5 nm.
4. Facility partner for ALD and CVD.
5. IP: file a provisional patent application before detailed disclosure to partners, if the route is to be patented.

---

## References

Elam et al., *Chem. Mater.* 15, 3507 (2003) and *J. Nanomater.* (2006) · Holt et al., *Science* 312, 1034 (2006) · Fornasiero et al., *PNAS* 105, 17250 (2008) · Tunuguntla et al., *Science* 357, 792 (2017) · *Beilstein J. Nanotechnol.* 8, 561 (2017) · *Nat. Commun.* (2023), ceramic thin-film composite sub-nm sieving · *Membranes* 10, 273 (2020) · *Materials* 11, 74 (2018) · Counter-diffusion CVD, *Membranes* 12, 102 (2022) · Copper release thresholds, Chalmers/DTU; ISO 15181 · ASTM D4194-23 · Sterlitech HP4750 data. Full links are in `PHASE0.md`.
