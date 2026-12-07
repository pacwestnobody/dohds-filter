#!/usr/bin/env python3
"""Numbers behind DESIGN-SPEC.md. Speculative: assumes Phase 0 passes.
Plate formulas: clamped circular plate, uniform pressure, edge stress = 3 p a^2 / (4 t^2)."""
import math

P_SEA = 1025 * 9.81 * 685 / 1e5          # bar outside at 685 m
OSM = 27.0                                  # bar, 35 g/L seawater
CP = 1.15                                   # concentration polarization factor at the face (with sweep)
VISC_5C = 1 / 1.52                          # permeance factor at 5 C vs 25 C (water viscosity ratio)

def plate_stress(p_bar, a_mm, t_mm):
    p = p_bar * 1e5; a = a_mm / 1e3; t = t_mm / 1e3
    return 3 * p * a * a / (4 * t * t) / 1e6   # MPa

print(f"Outside pressure at 685 m: {P_SEA:.1f} bar")
print("\n-- Why AAO cannot span the v0.1 lattice (100 um AAO, 55 bar) --")
for pitch in (4.0, 2.0, 1.0, 0.5):
    print(f"  post pitch {pitch} mm -> AAO edge stress {plate_stress(55, pitch/2, 0.1):8.0f} MPa")
print("\n-- Porous alumina support plate (spans lattice, carries AAO) at 55 bar, 70 bar test --")
for t in (1.5, 2.0, 3.0):
    print(f"  t={t} mm, 4 mm pitch -> {plate_stress(55, 2.0, t):5.1f} MPa (55 bar), {plate_stress(70, 2.0, t):5.1f} MPa (70 bar)")
print("\n-- AAO over support pores (support pore ~3 um, AAO 50 um) --")
print(f"  {plate_stress(70, 0.0015, 0.05):.2f} MPa")

# Pod face: 24-sided prism, 360 mm across, 1524 mm long, 120 mm end allowance
facets = 24; od = 360; L = 1524 - 120
facet_w = math.pi * od / facets
tile_l = 70.0; rows = int(L // tile_l)
tile_active = (facet_w - 8) * (tile_l - 8)   # 4 mm frame land each side
n_tiles = facets * rows
A_pod = n_tiles * tile_active / 1e6
print(f"\n-- Pod face: {facets} facets x {rows} rows, facet {facet_w:.1f} mm wide, tile {facet_w:.0f}x{tile_l:.0f} mm")
print(f"  tiles/pod {n_tiles}, active {A_pod:.3f} m2/pod (bare cylinder would be {math.pi*od*1524/1e6:.2f} m2)")

print("\n-- Output per pod and pods needed, 5 C water --")
print("  permeance  dP_membrane  NDP   flux    m3/day/pod  pods for 22 MGD  pods for 100 MGD  lift kWh/m3 (ideal)")
for perm in (1.5, 3, 10, 20):
    for dP in (45, 55, 67):
        ndp = dP - OSM * CP
        flux = perm * VISC_5C * ndp
        q = flux * A_pod * 24 / 1000
        print(f"  {perm:5.1f}      {dP:3d} bar    {ndp:4.1f}  {flux:6.1f}  {q:8.2f}    {22.44*3785/q:10,.0f}     {100*3785/q:10,.0f}      {(dP-1.7)/36:4.2f}")

# Option B: rotating disc stack inside the same 14 x 60 in envelope
print("\n-- Option B: rotating ceramic disc stack (same pod envelope) --")
D, hub, thick, gap, cover = 0.300, 0.060, 0.004, 0.004, 0.70
n_disc = int(1.400 // (thick + gap))
A_disc = 2 * math.pi / 4 * (D**2 - hub**2) * cover
A_B = n_disc * A_disc
print(f"  {n_disc} discs, {A_disc:.3f} m2 active each, {A_B:.1f} m2/pod ({A_B/A_pod:.0f}x the outer-face design)")
nu = 1.5e-6; rho = 1025
for rpm in (60, 120):
    w = rpm * 2 * math.pi / 60; R = D / 2
    Re = w * R * R / nu
    Cm = 0.146 * Re ** -0.2          # turbulent free disc, both faces (estimate)
    P = 0.5 * Cm * rho * w**3 * R**5
    print(f"  {rpm} rpm: tip {w*R:.2f} m/s, ~{P:.2f} W/disc, ~{P*n_disc:.0f} W/pod, ~{P*n_disc*10800/1e6:.2f} MW for 10,800 pods")
for perm in (3, 10):
    flux = perm * VISC_5C * (55 - OSM * CP)
    q = flux * A_B * 24 / 1000
    print(f"  {perm} LMH/bar at 55 bar: {q:.1f} m3/day/pod; 10,800 pods = {q*10800/3785:.0f} MGD; lift ~{q*10800*1.48/0.8/24/1000:.1f} MW")

# Permeate pressure drop through the ceramic (Darcy), 5 C water
print("\n-- Permeate pressure drop through the ceramic (Darcy, 5 C) --")
mu = 1.52e-3
def kozeny(eps, d, tau=3.0):          # rough permeability from porosity and pore diameter
    return eps * d * d / (32 * tau)
for flux_lmh in (47.3, 157.6):
    v = flux_lmh / 1000 / 3600
    seat = mu * v * 30e-6 / kozeny(0.35, 0.15e-6)
    supp = mu * v * 2e-3 / kozeny(0.37, 2e-6)
    print(f"  flux {flux_lmh:6.1f} LMH: seat layer {seat/1e5:.3f} bar, support plate {supp/1e5:.3f} bar")

# Process thickness budget per pore wall (ALD ~0.11 nm/cycle TMA/H2O)
print("\n-- Thickness per pore wall, 5 nm start --")
for name, d0, d1 in (("ALD", 5.0, 2.5), ("carbon", 2.5, 1.5), ("finish (mouth only)", 1.5, 0.75)):
    t = (d0 - d1) / 2
    extra = f", ~{t/0.11:.0f} ALD cycles" if name == "ALD" else ""
    print(f"  {name}: {d0} -> {d1} nm = {t:.2f} nm per wall{extra}")
