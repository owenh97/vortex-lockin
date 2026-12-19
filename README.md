# Riser Vortex-Induced Vibration Lock-In Predictor

> A vortex-induced vibration (VIV) lock-in predictor for subsea risers, built from first principles.

**The plain version:** ocean currents flow past an underwater pipe (a riser), shed swirling vortices, and shake it. If the shaking matches the pipe's natural frequency, it resonates ("lock-in") and fatigue-cracks. This project predicts when that happens, fast enough to sweep thousands of designs, so engineers can design the pipe so it never does.

![swirl demo](/advection.gif)

## Why this matters
Checking a single riser design for lock-in with full CFD can take hours, so engineers only ever test a handful and leave the design space mostly unexplored. The goal here: a neural surrogate trained on a from-scratch physics solver that answers in milliseconds, turning an hours-long check into a real-time design sweep.

## The approach
Three layers, built in order:
1. **Physics engine from scratch** — a 2D fluid solver (Navier–Stokes) coupled to a spring-mounted cylinder, written operator-by-operator so every term is understood, not imported.
2. **Neural surrogate** — run the slow solver a few hundred times, train a model to imitate it, predict lock-in instantly.
3. **Web app** — drag design knobs (diameter, tension, current), get instant lock-in risk + vibration estimate.

## Built from first principles
Navier–Stokes = three operators. Each built and tested in isolation before assembly:
- **Advection** (flow carries stuff) — `fluid-solver/advection.py` → see `advection.gif`
- **Diffusion** (viscosity spreads momentum) — the heat-equation Laplacian
- **Pressure** (enforces incompressibility) — `fluid-solver/pressure.py` → see `pressure_fix.png`

## Status / roadmap
- [x] Advection operator — tested (upwind, CFL-stable)
- [x] Pressure projection — tested (pile-ups erased 50×)
- [x] Diffusion operator — heat-equation Laplacian
- [ ] Assemble → lid-driven cavity (validation)
- [ ] Add fixed cylinder → vortex street (validate Strouhal ≈ 0.2)
- [ ] Couple moving cylinder → reproduce lock-in
- [ ] Generate dataset + train surrogate
- [ ] Web app
- [ ] Validate against OpenFOAM