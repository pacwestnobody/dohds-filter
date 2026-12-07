#!/usr/bin/env python3
"""Screening model: what a uniform (conformal) coating does to an AAO pore-size spread.

Assumptions (deliberately simple, for choosing starting pore size, not for predicting results):
- Starting pore diameters are normal(mean, sd). A conformal coat of thickness t shrinks every
  pore by 2t; pores that reach <= 0 are closed.
- Per-pore flow ~ d^4 (Hagen-Poiseuille). Real sub-nm flow is not Poiseuille; this only weights
  which pores carry the water.
- Salt passage per open pore: 0 below D_OK, 1 above D_LEAK, linear in between.
  Hydrated Na+ ~0.72 nm, Cl- ~0.66 nm diameter. Donnan (charge) rejection is ignored because it
  collapses at seawater ionic strength (Fornasiero 2008).
Output: open-pore fraction and estimated rejection for a range of coat thicknesses.
"""
import random, sys

D_OK, D_LEAK = 0.9, 1.6  # nm

def run(mean, sd, n=200_000, seed=1):
    rnd = random.Random(seed)
    pores = [max(0.0, rnd.gauss(mean, sd)) for _ in range(n)]
    print(f"\nAAO pores {mean} nm +/- {sd} nm (1 sd)")
    print(" target mean | open pores | salt rejection (est.)")
    for target in (1.6, 1.2, 1.0, 0.8, 0.6):
        t = (mean - target) / 2
        flow = salt = 0.0; open_ = 0
        for d in pores:
            dd = d - 2 * t
            if dd <= 0.28:        # smaller than a water molecule: closed
                continue
            open_ += 1
            q = dd ** 4
            p = 0 if dd <= D_OK else 1 if dd >= D_LEAK else (dd - D_OK) / (D_LEAK - D_OK)
            flow += q; salt += q * p
        rej = 1 - salt / flow if flow else float('nan')
        print(f"   {target:4.1f} nm   |  {open_/n:6.1%}   |  {rej:7.2%}")



def required_spread(target=0.8):
    """Final-pore spread (absolute, nm) needed for a given rejection, at a final mean of `target`."""
    print(f"\nFinal pores {target} nm mean: rejection vs final spread")
    for sd in (0.3, 0.2, 0.15, 0.1, 0.07, 0.05):
        # coat 0 from a distribution already at the target
        rnd = random.Random(2); flow = salt = 0.0
        for _ in range(200_000):
            dd = rnd.gauss(target, sd)
            if dd <= 0.28: continue
            q = dd ** 4
            p = 0 if dd <= D_OK else 1 if dd >= D_LEAK else (dd - D_OK) / (D_LEAK - D_OK)
            flow += q; salt += q * p
        print(f"  sd {sd:4.2f} nm -> rejection {1 - salt/flow:7.2%}")


if __name__ == "__main__":
    cases = [(20, 2.0), (10, 1.0), (5, 0.5), (3, 0.3), (5, 0.25)]
    if len(sys.argv) == 3:
        cases = [(float(sys.argv[1]), float(sys.argv[2]))]
    for m, s in cases:
        run(m, s)
    if len(sys.argv) != 3:
        for t in (0.8, 0.7):
            required_spread(t)
