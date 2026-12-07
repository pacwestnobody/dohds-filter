# DOHDS filter: a ceramic membrane for deep-ocean desalination

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24918579.svg)](https://doi.org/10.5281/zenodo.24918579)

**Designer: Kyle Miller** · Concept design, December 2026 · Licensed [CC BY 4.0](LICENSE)

> **Status: concept and test plan only.** No membrane has been made or tested yet. All performance figures are projections that assume the Phase 0 targets are met.

A reverse-osmosis membrane built from ceramic, for use on the seabed where the ocean supplies the pressure:

1. **AAO base:** anodic aluminum oxide with 2–5 nm pores.
2. **ALD narrowing:** atomic layer deposition of alumina narrows the pores to about 2.5 nm.
3. **Carbon lining:** a layer one to two atoms thick, laid down at 600 °C or below.
4. **Self-sizing finish:** a last step closes the pore mouths to about 0.7–0.8 nm. That passes water and blocks hydrated sodium and chloride ions.

The tiles sit on a porous alumina support, which keeps the brittle membrane in compression, and are serviced at the surface.

The central technical bet is step 4. Coatings that add the same thickness to every pore leave the pore sizes as spread out as before. To reach 99% salt rejection, the final pores must match to within about 0.07 nm.

## Documents

| File | What |
|---|---|
| [`WHITEPAPER.md`](WHITEPAPER.md) | Concept, what is known, risks, and the Phase 0 plan. Start here |
| [`ENGINEERING-REPORT.md`](ENGINEERING-REPORT.md) | DF-ER-001: requirements, membrane and ceramic design, manufacturing route, quality plan, qualification, risk register |
| [`PHASE0.md`](PHASE0.md) | Bench test plan: test rig, test sequence, pass/fail checkpoints, stop rules, budget |
| [`graphic/dohds-filter.html`](graphic/dohds-filter.html) | Concept drawings: pore narrowing, tile cross-section, pod layouts |
| [`zenodo/`](zenodo/) | PDF versions of all of the above |

## Calculations

```sh
python3 tools/pore_spread.py   # what uniform coating does to an AAO pore-size spread
python3 tools/spec_calcs.py    # stresses, pressure drops, area and output per pod
```

The outputs are saved in `model-output.txt` and `spec-calcs-output.txt`. `tools/render.sh` rebuilds the HTML pages from the Markdown (needs pandoc).

## Using this work

You may use, adapt and build on this design for any purpose, including commercial work, provided you credit **Kyle Miller** as the designer (CC BY 4.0). It is published openly as a defensive publication.

If you test any part of it, I'd like to hear the results, good or bad.

## How to cite

Miller, K. (2026). *A Ceramic Membrane for Deep-Ocean Desalination: Concept Design, Engineering Report and Phase 0 Test Plan* (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.24918579
