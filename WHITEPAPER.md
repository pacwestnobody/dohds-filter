# A Ceramic Membrane for Deep-Ocean Desalination

**Concept and Phase 0 plan**

Kyle Miller · December 2026 · Version 1.0 · DOI [10.5281/zenodo.24918579](https://doi.org/10.5281/zenodo.24918579) · © 2026 Kyle Miller, licensed CC BY 4.0

> **Status.** This is a concept with a test plan. It is not a demonstrated technology. No membrane has been made or tested yet. Performance figures marked *projected* assume the Phase 0 targets in §6 are met.

---

## Summary

Reverse osmosis (RO) makes most of the world's desalinated seawater. It runs on polymer membranes that need high-pressure pumps, foul over time, and are replaced every few years. A new group of projects puts RO membranes on the seabed, where the ocean supplies the pressure. These projects project 30–50% energy savings over plants on land, and the first one has started producing water in Norway.

This paper proposes a **ceramic membrane** for that setting:

- The base is a thin disc of anodic aluminum oxide (AAO), a ceramic full of straight, uniform pores.
- The pores are narrowed by atomic layer deposition (ALD) of alumina, then lined with a thin layer of carbon.
- A final self-sizing step closes the pore mouths to about 0.8 nm. That is small enough to pass water molecules and block the hydrated sodium and chloride ions in seawater.

Membrane tiles sit on a porous alumina support and are serviced at the surface.

Every step of this route has been shown separately in published research. As far as we found, nobody has combined them into a membrane that rejects seawater salt. Our modelling shows why: coatings that add the same thickness to every pore leave the **spread in pore size** unchanged, and a small number of oversized pores is enough to let salt through. Making the final step self-sizing is the central technical bet.

**Phase 0** is a bench program of 4–6 months and about $15k–50k. It tests that bet on coin-sized discs, with pass/fail checkpoints and stop rules set in advance. It answers one question: can a carbon-lined AAO disc reject at least 99% of the salt in seawater at a useful flow, and survive seawater pressure?

---

## 1. The problem

### 1.1 Desalination energy

Seawater RO pushes water through a membrane against the osmotic pressure of the salt, about 27 bar for ordinary seawater. Modern plants use roughly 3 kWh per cubic meter, most of it in high-pressure pumps, even with energy recovery. Energy is the largest running cost.

### 1.2 Deep-ocean RO

At about 300 m and deeper, the ocean is at or above the pressure an RO membrane needs. Placing membranes there removes the high-pressure feed pumps, the seawater intake and pretreatment, and the concentrated brine outfall. Brine stays at depth and disperses in the currents.

The cost moves rather than disappearing. The fresh water comes out of the membrane at low pressure and must be **pumped up** to the surface. That lift takes about 1–1.5 kWh/m³. No membrane can avoid it, because the osmotic pressure of seawater sets the floor. What deep RO saves is the energy wasted pumping brine and pretreating the intake. Developers working on this (Flocean, OceanWell and Waterise) project 30–50% energy savings, and Flocean has reported first water from a plant at about 500 m depth in Norway.

### 1.3 Why a different membrane

Deep-ocean RO currently uses standard polymer membrane elements. A membrane designed for this setting would ideally have:

- **No high-pressure housing.** The membrane is loaded in compression against a solid support, which ceramics handle best.
- **Long service life with refinishing at the surface.** Inorganic materials can be cleaned and refinished in ways polymers cannot.
- **Higher water permeance.** Each extra liter per square meter means fewer membrane modules on the seabed, and module count drives cost offshore.
- **Defined pore geometry.** That allows rejection by size, not by the chemistry of a dense polymer film.

---

## 2. The concept

### 2.1 Pore structure

AAO forms when aluminum is anodized: a hexagonal array of straight pores, available commercially with diameters from about 2 nm to 200 nm. The proposed route narrows those pores in four steps:

| Step | Process | Pore diameter (5 nm start) | Purpose |
|---|---|---|---|
| 1 | AAO as made or bought | about 5 nm | Straight, parallel pores; mechanical base |
| 2 | ALD alumina, about 11 cycles | about 2.5 nm | Even, controlled bulk narrowing |
| 3 | Carbon lining by chemical vapor deposition (CVD), ≤ 600 °C | about 1.5 nm | Carbon pore wall; protects AAO from dissolving in water |
| 4 | Self-sizing finish at the pore mouth | about 0.7–0.8 nm | Salt rejection |

A hydrated sodium ion is about 0.72 nm across and a water molecule about 0.28 nm. A 0.7–0.8 nm mouth is meant to let water through and block salt by size.

The carbon lining comes from published work on carbon nanotubes. Tubes narrower than 2 nm have carried water hundreds to thousands of times faster than classical flow theory predicts. Tubes 0.8 nm across have rejected chloride about as well as commercial membranes. Whether a thin carbon lining inside alumina keeps any of that flow advantage is an open question (§5).

### 2.2 The tile

The AAO does not span open space. At 55 bar across the membrane, a 100 µm AAO sheet spanning a 4 mm gap would be stressed to about 1,650 MPa, far beyond what it can take. Instead, each tile is a stack, from the seawater side in:

1. **Carbon-lined AAO, 50 µm.** The selective layer, facing the seawater.
2. **Fine alumina seat layer.** Gives the AAO a flat, fine-pored surface to rest on.
3. **Porous alumina support, 2 mm.** Carries the load. About 5 MPa at 70 bar, a factor of safety of about 8.
4. **Dense alumina ribs, 4 mm apart.** The channels between them carry the fresh water away.
5. **Dense frame.** Takes the edge seal and O-rings.

Seawater pressure pushes the AAO onto its support, so the brittle layer is only ever in compression. There is no copper on the tile. Antifouling copper glaze goes on separate guard parts nearby, because glaze firing and carbon processing can't share a part (details in the engineering report).

### 2.3 Fitting tiles into a pod

The design uses sealed pods 14 in across and 60 in long that mount on a seabed structure and come up to the surface for service. Two layouts were sized:

| | A: tiles on the pod's outer wall | B: spinning disc stack inside the pod |
|---|---|---|
| Membrane area per pod | 1.16 m² | 16.5 m² |
| Fresh water per pod, *projected* | 1.3 m³/day | 18.8 m³/day |
| How salt buildup at the face is cleared | Pod spins or a sweep blade passes | The stack spins |
| Main added risk | None significant | One rotary seal per pod |

The projections assume 3 L/m²/h per bar of permeance (about 2–3× today's seawater membranes), 55 bar across the membrane, and 5 °C water. Option B gets 14× the membrane area in the same pod and is the recommended layout. Both are driven by seawater-hydraulic motors fed from a central pump, so no oil is used at depth.

---

## 3. Why this might matter beyond deep RO

If the membrane works, it is a ceramic RO membrane with defined pores. That could also matter on land:

- **Seawater and brackish-water RO plants** on land, which already exist by the thousand.
- **Sulfate removal and nanofiltration**, where partial salt rejection (80–98%) is already useful.
- **Harsh feeds** (hot, solvent-bearing or abrasive) where polymer membranes degrade.

The deep-ocean application is the most demanding target, but it isn't the only one.

---

## 4. What is known

| Element | Status in published work |
|---|---|
| AAO discs, 2–200 nm pores | Commercial products |
| ALD narrowing of AAO pores | Demonstrated (for example 40 nm to 10 nm through 70 µm long pores) |
| Carbon lining of AAO by CVD | Demonstrated. The lining narrows pores and protects AAO in water |
| Water flow in sub-2 nm carbon nanotubes | Demonstrated at lab scale, far above classical prediction |
| Salt rejection by 0.8 nm carbon nanotube pores | Demonstrated in lipid membranes (CNT porins) |
| Self-limiting deposition that closes pores to a set size | Demonstrated for gas-separation silica membranes |
| Ceramic membrane with ≥ 99% seawater NaCl rejection | **Not demonstrated.** Zeolite and silica membranes have reached about 77–93% under milder conditions; an ALD-type layer on AAO reached about 30% |
| AAO durability over years in seawater | **Unknown** |

---

## 5. Main risks

1. **Pore spread.** The final pores must match to within about 0.07 nm (1 sd) to reach 99% rejection. Coatings that add the same thickness everywhere can't achieve that from any AAO on the market (best modelled case: about 79%). A self-sizing final step is required and has not been demonstrated for this use.
2. **Flow advantage may not survive.** Carbon deposited inside a template is often disordered, not smooth graphite. The membrane may reject salt without flowing faster than polymer membranes.
3. **Brittleness and long-term chemistry.** AAO is brittle and can turn to boehmite in warm water. The carbon lining and the compressive support address both, but there is no long-term data.
4. **Manufacturing scale.** A 54 MGD plant (option B, 10,800 pods) would need about 45 million tiles. Phase 0 says nothing about cost at that scale.
5. **System economics.** Deep-ocean RO still pays about 1–1.5 kWh/m³ to lift the fresh water. A better membrane reduces the number of modules, not that floor.

---

## 6. Phase 0 plan

**Question:** can a carbon-lined AAO disc reject ≥ 99% NaCl at seawater strength (32,000 mg/L, 55 bar) at ≥ 1.5 L/m²/h per bar, and survive 70 bar?

**Method:**
- **Discs:** commercial AAO, 25 mm.
- **Processing:** ALD and carbon CVD at a shared university facility. About 36 recipes, three discs each.
- **Controls:** a commercial seawater RO membrane (positive) and bare AAO (negative).
- **Testing:** a 69 bar stirred test cell. Gas flow is checked after every process step, so failing recipes are dropped before the expensive salt tests.

**Checkpoints:**

| Checkpoint | Pass |
|---|---|
| G0 Rig works | Commercial membrane reads 99.5–99.8% NaCl |
| G1 Pores narrowed | Gas and neutral-solute tests show sub-nm pores |
| G2 Brackish water | ≥ 95% NaCl at 2,000 mg/L |
| G3 Seawater | ≥ 99.0% NaCl at ≥ 1.5 L/m²/h/bar, on the **worst** of three discs |
| G4 Durability | 100 h at pressure, 1,000 pressure cycles, 30-day seawater soak with no loss |

**Stop rules, set in advance:**
- **No disc reaches 90% after two rounds:** pivot. Either seal the pores with fixed-size plugs, or use AAO only as a support for conventional chemistry.
- **Salt rejection passes but the flow advantage doesn't:** record it as a durable ceramic membrane, without the speed claim.
- **80–98% rejection:** record it as a nanofiltration result. That range is useful in other markets.

**Budget and time:** about $15k–50k and 4–6 months, set mainly by access to ALD and CVD tools.

---

## 7. After Phase 0

If Phase 0 passes:
1. Confirm the result in a crossflow test cell.
2. Make larger custom AAO tiles.
3. Qualify the full ceramic tile at 70 bar.
4. Build and test one pod in a pressure tank.
5. Put one pod at sea on a test frame for six months.

Each step has its own pass criteria in the engineering report.

---

## 8. What this project needs now

- **A facility partner** with ALD and CVD tools and an external-user program.
- **Phase 0 funding** of about $15k–50k.
- **Membrane-testing advice** from an academic or industrial RO lab, to check the protocol before discs are made.

---

## References

1. Elam, J. W. et al. Conformal coating on ultrahigh-aspect-ratio nanopores of anodic alumina by atomic layer deposition. *Chem. Mater.* 15, 3507 (2003).
2. Holt, J. K. et al. Fast mass transport through sub-2-nanometer carbon nanotubes. *Science* 312, 1034 (2006).
3. Fornasiero, F. et al. Ion exclusion by sub-2-nm carbon nanotube pores. *PNAS* 105, 17250 (2008).
4. Tunuguntla, R. H. et al. Enhanced water permeability and tunable ion selectivity in subnanometer carbon nanotube porins. *Science* 357, 792 (2017).
5. Liquid permeation and chemical stability of anodic alumina membranes. *Beilstein J. Nanotechnol.* 8, 561 (2017).
6. Ceramic thin-film composite membranes with tunable subnanometer pores for molecular sieving. *Nat. Commun.* (2023).
7. Vertically aligned carbon nanotube membranes: water purification and beyond. *Membranes* 10, 273 (2020).
8. Inorganic membranes: preparation and application for water treatment and desalination. *Materials* 11, 74 (2018).
9. TechCrunch, "A new wave of desalination startups argues that deeper is better," 10 Dec 2024; Flocean first-water release, Business Wire (2026).

Supporting files in this record: *DOHDS Filter: Engineering Design and Manufacturing Report* (DF-ER-001), the Phase 0 test plan, the concept drawings, and the calculation scripts (`tools/pore_spread.py`, `tools/spec_calcs.py`).
