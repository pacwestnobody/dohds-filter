# DOHDS filter: Phase 0 concept design and test plan

Designer: Kyle Miller. 2026-12-06. DOI [10.5281/zenodo.24918579](https://doi.org/10.5281/zenodo.24918579). © 2026 Kyle Miller, licensed CC BY 4.0. Scope: **the membrane only.** No plant, pods, rings or pipeline.

Source design: the designer's manufacturing guide v0.1 (1 Sep 2025, unpublished draft). The route: take AAO (anodic aluminum oxide), narrow the pores by plating them (ALD), then line them with carbon so the inner diameter reaches a salt-rejecting size.

---

## 1. The question Phase 0 answers

> Can an AAO disc, narrowed and carbon-lined, reject seawater salt at a useful water flow, and survive seawater pressure?

The answer comes as two numbers on a coin-sized disc:

| Number | Commercial seawater RO today | Phase 0 pass | DOHDS target |
|---|---|---|---|
| NaCl rejection, 32,000 mg/L at 55 bar | ~99.7% | **≥ 99.0%** | ≥ 99.5% |
| Water permeance (LMH/bar) | ~1–1.5 | **≥ 1.5** | ≥ 3 |

LMH/bar means liters per m² per hour for each bar of driving pressure.

Nothing at plant scale is tested in Phase 0. A pass means "worth funding Phase 1 (bigger tiles, long runs)". It does not mean "works in the ocean".

---

## 2. What the research says

| Piece | Status | Source |
|---|---|---|
| AAO discs, 2–200 nm pores | **Commercial.** 20 nm, 13 mm: about $23/disc. 10 nm, 25 mm: about $136/disc. 2–4 nm and 5 nm anisotropic discs listed | SPI/InRedox, Whatman Anodisc |
| ALD shrinking AAO pores | **Shown.** 40 nm → 10 nm with 15 nm of Al₂O₃ through 70 µm long pores. Each cycle needs long exposures (around 130 s for 10 nm pores), and the time grows as the pores close | Elam et al. 2003, 2006 |
| Carbon lining AAO by CVD | **Shown.** Acetylene above 600 °C deposits carbon on the pore walls and narrows them. Longer runs fill the pores solid | Several template-CVD papers |
| Carbon coat protects AAO in water | **Shown.** Bare AAO dissolves and redeposits in water; amorphous carbon CVD coating stabilizes it | Beilstein J. Nanotechnol. 2017 |
| Sub-nm salt-rejecting pores made from AAO this way | **Not found.** The closest result is an MLD TiO₂ layer on AAO with ~1 nm pores, which rejected only ~28–32% of NaCl | NF/MLD patent and papers |
| Inorganic membranes at seawater salt levels | **Weak so far.** Zeolite MFI ~77% NaCl, >93% on seawater ions at low pressure. Silica up to 91%, at low flow | Zeolite/silica RO reviews |
| Fast water flow in small CNTs | **Shown in lab.** Sub-2 nm CNTs carry 100–1000× the flow continuum theory predicts. 0.8 nm CNT porins reject Cl⁻ about as well as commercial membranes | Holt 2006; Tunuguntla 2017; 2020 follow-up |
| Charge-based (Donnan) salt rejection | **Fails at seawater strength.** Up to 98% in dilute salt, falling as concentration rises | Fornasiero 2008 |
| Fast flow in AAO-template carbon | **Doubtful.** Template carbon walls are partly amorphous, with more defects than CVD-grown CNTs. The slip that makes CNTs fast may be missing | Majumder/Hinds; AAO-CNT review |
| Self-limiting deposition (stops where the pore closes) | **Shown for gas separation** (counter-diffusion CVD silica). Not found for liquid desalination on AAO | Counter-diffusion CVD papers |
| AAO long term in seawater | **Unknown.** Hot water turns AAO into boehmite and closes the pores. Pseudo-boehmite can form at 40–50 °C. No seawater data found | Anodizing/AAO stability papers |
| Cu₂O antifouling | Paints need ~7–10 µg Cu/cm²/day to stop fouling. No data found for a Cu₂O **glaze** | Chalmers/DTU field studies; ISO 15181 |

**Summary:** every step of the route has been shown separately. A version of the combined route that hits seawater rejection has not been found. The carbon-lining step may give size control without the CNT flow bonus.

---

## 3. The key engineering finding: pore spread

`tools/pore_spread.py` models what plating does to a set of AAO pores. Every coating step (ALD, carbon) adds the same thickness to every pore, so the **absolute spread stays the same**. Water flow per pore goes as roughly d⁴, so the few largest pores carry a large share of the water. Those are the pores that leak salt.

Estimated salt rejection after uniform coating, from the screening model:

| Starting AAO | Final mean 1.0 nm | Final mean 0.8 nm | Final mean 0.6 nm |
|---|---|---|---|
| 20 ± 2 nm | 0.2% | 0.3% | 0.3% |
| 10 ± 1 nm | 3% | 4% | 5% |
| 5 ± 0.5 nm | 20% | 29% | 39% |
| 3 ± 0.3 nm | 45% | 63% | 79% |

Final spread needed for high rejection, at a 0.8 nm final mean:

| Final spread (1 sd) | Rejection |
|---|---|
| 0.20 nm | 84% |
| 0.10 nm | 97% |
| **0.07 nm** | **99.3%** |
| 0.05 nm | 99.9% |

So the final pores must agree to within **about a quarter of an atom's width**. Uniform coating alone can't get there from any AAO on the market. This is the result Phase 0 is built around.

The final narrowing therefore has to be **self-sizing**: a step that closes big pores more than small ones, or that stops on its own at a fixed size. There are three candidates, all tested in Phase 0:

1. **Counter-diffusion finish.** Precursor (e.g. TMA) comes in from the feed face and water vapor from the permeate face. Deposit forms where they meet and stops when that pore closes. Large pores pass more precursor, so they are hit hardest. Shown for gas-separation silica; untested here.
2. **Flow-through finish.** Push a dilute reactive solution or vapor through under pressure. The fastest-flowing (largest) pores receive the most deposit. Same logic, simpler apparatus.
3. **Fixed-size plugs.** Seal the pore mouths with molecules or tubes that have a set diameter (true small-diameter CNTs or similar), so the AAO only has to hold them. This is the Route A idea from the v0.1 guide, with the AAO as a holder.

Model limits: Poiseuille weighting and a ramp-shaped leak curve are rough at sub-nm sizes. The model is for choosing starting discs and deciding where to spend effort, not for predicting test results.

---

## 4. Coupon concept design

### 4.1 Layer stack (Phase 0 coupon)

```
 feed (salt water, stirred)
 ─────────────────────────────────────────────
  [optional] rim chemistry: light oxidation (COOH/OH) at pore mouths
  self-sizing finish (counter-diffusion or flow-through), at the pore mouth only
  carbon lining, CVD (acetylene/Ar, 600–700 °C): narrows + protects AAO
  ALD Al2O3: bulk narrowing to ~2–3 nm
  AAO disc, 25 mm, 50–60 µm thick, smallest pore grade available
 ─────────────────────────────────────────────
  porous stainless support (in the test cell)
 permeate
```

Left out of Phase 0 on purpose: the Cu₂O glaze, the ceramic carrier, the bonded frame, and the curved/cylindrical form. They are tested only after the membrane passes (see §8).

### 4.2 Why these choices

- **Buy the AAO, don't make it.** Commercial discs remove months of anodizing work and give a known starting point. Making custom AAO is a Phase 1 task, needed only if no commercial grade gives a narrow enough spread.
- **Smallest grade first** (2–4 nm, 5 nm, then 10 nm). §3 shows the spread scales with starting size, so the smallest pores give the best chance.
- **Carbon after ALD**, not instead of it. ALD gives controlled bulk narrowing. Carbon then gives a carbon pore wall and protects the AAO from dissolving in water.
- **Narrow selective layer at the mouth.** Only a short section needs to be sub-nm, and a short section keeps flow high. The finish step is aimed at the feed face.
- **Disc size 25 mm**, to fit the HP4750 cell with its reducer (2.24 cm² active area). Confirm the fit with Sterlitech before buying.

### 4.3 Coupon groups

| Group | What | Why |
|---|---|---|
| **P (positive control)** | Commercial seawater RO flat sheet | Proves the rig and the analysis give the right answer (~99.7%) |
| **N (negative control)** | Bare AAO disc | Should show ~0% rejection and high flow. Proves leaks are measurable |
| **R1 (the designed route)** | AAO → ALD → carbon → self-sizing finish → rim | The main test |
| **R1-x** | Same route with steps left out | Shows what each step contributes |
| **F (fallback)** | Polyamide made by interfacial polymerization on ALD-narrowed AAO | Known chemistry on a ceramic support. Tells you whether AAO can hold seawater pressure. A possible product even if R1 fails |

---

## 5. Test rig

| Item | Spec / note | Est. cost (quote before buying) |
|---|---|---|
| Sterlitech HP4750 stirred cell, with 2.24 cm² reducer | 69 bar max at room temperature. 14.6 cm² standard area | ~$2–4k (estimate) |
| N₂ cylinder + regulator rated ≥ 70 bar outlet | Pressurizes the cell | ~$500–1,000 |
| Stir plate, ≥ 500 rpm | Limits salt buildup at the membrane | ~$200 |
| Analytical balance, 0.1 mg, with logging | Flow by weight: 1 LMH/bar × 40 bar × 2.24 cm² ≈ 9 mL/h | ~$1–2k |
| Conductivity meter, µS to 100 mS range | NaCl and MgSO₄ rejection | ~$500 |
| **Gas permeance jig (DIY)** | Small volume, pressure transducer and valves. Measures pressure decay of He, N₂ and SF₆ through a dry disc | ~$300–600 |
| Blast shield, relief valve, cage | Required (see §9) | ~$300 |
| Cold bath or chiller | 5 °C runs, to match deep water | ~$500–1,500 |

A crossflow cell (e.g. Sterlitech CF042) is a Phase 1 item. Use it once a coupon passes, to rule out stirred-cell artifacts.

### Outsourced

| Service | Where | Rate found |
|---|---|---|
| ALD (Al₂O₃) | University shared nanofab | $15/h academic, $50/h commercial (Boston College). $144 per 24 h run + $55/h staff (U. Florida) |
| Carbon CVD (acetylene) | The same nanofab, or a contract lab | Ask. Don't run acetylene at home |
| SEM / TEM, Raman | The same facility | Hourly |
| TOC (neutral-solute tests), ICP (Al and Cu in water) | Contract water lab | Per sample |

---

## 6. Test sequence per coupon (cheapest and non-destructive first)

| Step | Test | Conditions | What it tells you |
|---|---|---|---|
| T1 | Gas permeance He / N₂ / SF₆ | Dry, 1–3 bar, after **every** process step | Whether the pores shrank. He/N₂ above 2.65 (the Knudsen ratio) and SF₆ (~0.55 nm) blocked point to sub-nm pores. A sudden jump means a crack |
| T2 | Pure-water permeance | DI water, 5 / 10 / 20 bar | LMH/bar. Should be linear with pressure; if not, the disc is cracking or compacting |
| T3 | Neutral-solute sizing | Glycerol, glucose, sucrose, raffinose, 200 mg/L each, 10 bar | Pore size **and spread** without SEM. Measured by TOC |
| T4 | MgSO₄ | 2,000 mg/L, 10 bar | Nanofiltration-level screen |
| T5 | NaCl, brackish | 2,000 mg/L, 15.5 bar | First salt gate |
| T6 | NaCl, seawater | 32,000 mg/L, 55 bar, 25 °C, then 5 °C | **The Phase 0 number** |
| T7 | Stir-speed sweep | T6 at 300 / 600 / 900 rpm | Corrects for salt buildup at the membrane, giving the true rejection |
| T8 | Hold | 55 bar, 100 h | Drift and creep |
| T9 | Pressure cycling | 0 ↔ 55 bar, 1,000 cycles | Cracking in the brittle AAO |
| T10 | Soak | Artificial seawater, 30 days, at 5 °C and 25 °C. ICP for Al | Whether AAO dissolves or turns to boehmite |
| T11 | Post-mortem | SEM cross-section on pass and fail coupons | Why it passed or failed |

Each condition runs on at least 3 coupons. Report the mean and the worst. **Only the worst coupon counts toward a gate.**

---

## 7. Experiment matrix and gates

### 7.1 Matrix (round 1)

| Factor | Levels |
|---|---|
| Starting AAO | 2–4 nm, 5 nm, 10 nm |
| ALD Al₂O₃ thickness | Aim the bulk at 3 nm, 2 nm |
| Carbon CVD time | short / medium |
| Self-sizing finish | none, counter-diffusion, flow-through |

That's 3 × 2 × 2 × 3 = 36 recipes × 3 coupons = **108 coupons**, plus about 20 controls and about 15 fallback (F) coupons. Run the T1 gas test after each step to drop dead recipes early. Most recipes should be cut before the salt tests.

### 7.2 Gates

| Gate | Pass condition | If it fails |
|---|---|---|
| **G0 Rig** | P coupons read 99.5–99.8% NaCl at T6. N coupons read under 5% | Fix the rig before testing anything else |
| **G1 Narrowing** | T1 shows sub-nm behaviour and T3 shows raffinose ≥ 90% rejected, glucose ≥ 50% | Adjust the ALD/CVD recipe |
| **G2 Brackish** | T5 ≥ 95% NaCl at ≥ 1 LMH/bar | Pore spread is too wide. Focus on the finish step |
| **G3 Seawater** | T6/T7 ≥ 99.0% NaCl at ≥ 1.5 LMH/bar on the **worst** of 3 | See §7.3 |
| **G4 Durability** | T8–T10: rejection drops < 0.5 points, no cracks, Al leaching flat | Change the protective coat or support design |

### 7.3 Stop or pivot rules (decided now, before results are in)

- **After 2 full rounds, best R1 coupon under 90% NaCl at T6:** the AAO + plating route can't control the spread. Pivot to option 3 (fixed-size plugs), or keep AAO only as the support for F.
- **R1 passes rejection but permeance is under 1 LMH/bar:** the carbon gives size control but no fast flow. It is still a robust ceramic membrane, which may have value, but not the 3× claim.
- **F passes and R1 doesn't:** a ceramic-supported polyamide membrane is a real but smaller result. It is not new chemistry.
- **R1 reaches 80–98%:** that range is useful for sulfate removal or brackish water even if seawater RO fails. Record it as a separate result.

---

## 8. After Phase 0, only if G3 passes

1. Crossflow cell confirmation (CF042-type).
2. Custom AAO (two-step anodizing, per the v0.1 guide §4) to get bigger tiles and a narrower spread.
3. Bonding to the ceramic carrier, and the §17 support lattice at 70 bar.
4. Cu₂O glaze. Decide first whether the glaze sits only on the frame or covers the active face. The v0.1 stack is unclear on this. Bench-test copper release against 7–10 µg/cm²/day, and Cu²⁺ interaction with the carbon.
5. Curved and cylindrical tiles for the pod face.

---

## 9. Safety

- **The 55–69 bar gas-pressurized cell stores real energy.** Fill it nearly full with liquid so there is little gas headspace, fit a relief valve below the cell rating, and keep a blast shield or cage in place every time it's under pressure. Never open the cell under pressure.
- **ALD and CVD at a facility only.** TMA (the ALD precursor) ignites on contact with air. Acetylene and hydrogen at 600–800 °C need gas monitoring and interlocks.
- Nanomaterial dust (carbon, AAO fragments): handle wet, use a respirator for any dry scraping.
- Copper waste (glaze work, Phase 1): collect it and don't pour it down the drain.

---

## 10. Rough budget and time (estimates; quote everything)

| Item | Range |
|---|---|
| AAO discs (~150, mixed grades) | $3k–15k (the 10 nm grade is the costly one) |
| Test rig (§5) | $5k–10k |
| Facility time: ALD, CVD, SEM (about 40–80 h plus runs) | $3k–12k |
| Contract analysis (TOC, ICP, about 150 samples) | $3k–8k |
| Controls, chemicals, gases | $1k–3k |
| **Total** | **about $15k–50k** |
| Time | about 4–6 months, with ALD/CVD access as the bottleneck |

---

## 11. Open decisions

1. **Facility partner.** ALD and CVD need a university nanofab or a contract lab. Some facilities require an academic collaborator. Pick one near you and ask for external rates.
2. **IP:** this design is published openly under CC BY 4.0 as a defensive publication. Anyone may use it with credit to the designer.
3. **Fallback group (F): yes or no.** Recommended yes. It's cheap and tells you whether the AAO support survives regardless of R1.
4. **Smallest AAO first:** order samples of the 2–4 nm and 5 nm grades before committing to the full matrix.

---

## Sources

- Elam et al., ALD in AAO (Chem. Mater. 2003; J. Nanomater. 2006): <https://experts.colorado.edu/display/pubid_31347>, exposure-time method in <https://uspto.report/patent/grant/8,518,845>
- ALD for membranes review: <https://hal.umontpellier.fr/hal-01954940v1/file/Chemistry%20of%20Materials%202018,%2030,%207368-7390.pdf>
- Ceramic thin-film composite, ALD on AAO, sub-nm sieving (Nat. Commun. 2023): <https://www.nature.com/articles/s41467-023-42495-w>
- MLD TiO₂ NF on AAO, NaCl ~28%: <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11033860>
- AAO liquid permeation and stability, carbon coat stabilizes: <https://pmc.ncbi.nlm.nih.gov/articles/PMC5355881/>
- Template CVD carbon in AAO: <https://www.sciencedirect.com/science/article/abs/pii/S0008622314007489>, <https://www.sciencedirect.com/science/article/abs/pii/S138718110700460X>, <https://www.researchgate.net/publication/226404921>
- AAO-CNT structure and defects review: <https://link.springer.com/content/pdf/10.1007/s11434-011-4892-2.pdf>
- Fluid flow in CNTs and nanopipes (amorphous template walls): <https://www.researchgate.net/publication/51427577_Fluid_flow_in_carbon_nanotubes_and_nanopipes>
- Holt et al. 2006, sub-2 nm CNT fast transport: <https://meetings.aps.org/Meeting/MAR06/Session/Y18.12>
- CNT porins (Tunuguntla 2017; 2020 follow-up): <https://www.pubmed.gov/28839070/>, <https://pmc.ncbi.nlm.nih.gov/articles/PMC7494338>
- Fornasiero 2008, ion exclusion by sub-2 nm CNTs: <https://pmc.ncbi.nlm.nih.gov/articles/PMC2582302>
- VACNT desalination review (Membranes 2020): <https://doi.org/10.3390/membranes10100273>
- Inorganic RO membranes (zeolite, silica): <https://www.mdpi.com/1996-1944/11/1/74>, <https://doi.org/10.3390/membranes10020027>
- Counter-diffusion CVD: <https://doi.org/10.3390/membranes12020102>
- AAO hydration and sealing: <https://psec.uchicago.edu/Papers/Chemical_Reviews_Anodic_oxide_films_on_aluminum.pdf>, <https://link.springer.com/article/10.1007/BF02699038>
- AAO mechanical properties: <https://pmc.ncbi.nlm.nih.gov/articles/PMC2493467>
- AAO discs: <https://www.2spi.com/category/isotropic-20>, <https://2spi.com/item/aaoa225-ca>, <https://www.cytivalifesciences.com/en/us/products/items/whatman-anopore-inorganic-membranes-p-05830>
- HP4750 stirred cell: <https://www.sterlitech.com/faqs/hp4750-stirred-cell>
- ASTM D4194 (RO/NF device test methods): <https://store.astm.org/d4194-23.html>
- Stirred cell vs crossflow: <https://repository.lboro.ac.uk/articles/Evaluation_and_comparison_of_protein_ultrafiltration_test_results_dead-end_stirred_cell_compared_with_a_cross-flow_system/9241853>
- Copper release thresholds: <https://research.chalmers.se/publication/519111/file/519111_Fulltext.pdf>, <https://www.iso.org/standard/42868.html>
- Facility rates: <https://www.bc.edu/bc-web/research/sites/vice-provost-for-research/about/research-facilities/cleanroom.html>, <https://nrf.aux.eng.ufl.edu/ccb/resource.asp?id=9>
