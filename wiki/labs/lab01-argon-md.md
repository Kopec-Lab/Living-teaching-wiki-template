---
title: "Lab 1: Energy Minimization & Short MD of Liquid Argon"
source: raw/labs/Lab01_argon_md.md
software: "Python 3.11 + OpenMM 8.x (or GROMACS 2024+)"
last_updated: 2026-10-01
topics:
  - "[[lennard-jones-potential]]"
  - "[[molecular-dynamics-integration]]"
---

# Lab 1: Energy Minimization & Short MD of Liquid Argon

## Learning Objective & System Setup
Build, minimize, equilibrate, and stress-test a simple monoatomic Lennard-Jones fluid to connect [[lennard-jones-potential]] and [[molecular-dynamics-integration]] in practice (ILO3, see [[exam-coverage]]) `[raw/labs/Lab01_argon_md.md]`.

- **System:** 256 Lennard-Jones Argon atoms ($\sigma = 0.340\text{ nm}$, $\varepsilon = 0.996\text{ kJ/mol}$) in a $3.0 \times 3.0 \times 3.0\text{ nm}$ cubic periodic box `[raw/labs/Lab01_argon_md.md]`.
- **Cutoff check:** $r_c = 1.0\text{ nm} < L/2 = 1.5\text{ nm}$ (satisfies minimum image convention) `[raw/labs/Lab01_argon_md.md]`.
- **Software stack:** Python 3.11 + OpenMM 8.x (or GROMACS 2024+) `[raw/labs/Lab01_argon_md.md]`.

## Workflow Steps
1. Place 256 Argon atoms on a perturbed cubic lattice inside the $3.0\text{ nm}$ periodic box `[raw/labs/Lab01_argon_md.md]`.
2. Configure the Lennard-Jones potential with cutoff $r_c = 1.0\text{ nm}$ `[raw/labs/Lab01_argon_md.md]`.
3. Perform steepest-descent energy minimization until $F_{\max} < 100\text{ kJ mol}^{-1}\text{ nm}^{-1}$ `[raw/labs/Lab01_argon_md.md]`.
4. Run 100 ps of NVT MD at $T = 94.4\text{ K}$ with $\Delta t = 2\text{ fs}$ using Velocity Verlet / Langevin dynamics `[raw/labs/Lab01_argon_md.md]`.
5. Run 5 ps stability stress tests at $\Delta t = 5\text{ fs}$ and $\Delta t = 20\text{ fs}$ and compare potential energy traces `[raw/labs/Lab01_argon_md.md]`.

## Expected Benchmarks & Verification
- **Minimized potential energy:** Converges smoothly to $-1,450$ to $-1,550\text{ kJ/mol}$ across the 256 atoms `[raw/labs/Lab01_argon_md.md]`.
- **Structural validation ($g(r)$):** First peak of the Argon radial distribution function appears near $0.37\text{–}0.38\text{ nm}$, matching $r_{\min} = 2^{1/6}\sigma \approx 0.382\text{ nm}$ `[raw/labs/Lab01_argon_md.md]` (confirming [[contradictions]] `C001`).
- **Timestep blow-up:** At $\Delta t = 20\text{ fs}$, integration stability breaks down and coordinates diverge to `NaN` `[raw/labs/Lab01_argon_md.md]`.

## Troubleshooting Notes
- If the simulation crashes immediately at $\Delta t = 2\text{ fs}$, confirm that steepest-descent minimization reached $F_{\max} < 100\text{ kJ mol}^{-1}\text{ nm}^{-1}$ before starting dynamics `[INFERENCE]`.
- If RDF values show artificial periodicity beyond $1.5\text{ nm}$, check that $r_c$ does not exceed $L/2 = 1.5\text{ nm}$ `[raw/lectures/L02_molecular_dynamics.md, Slide 8–10]`.

## Related Pages
- Source record: [[Lab01_argon_md]]
- Theory: [[lennard-jones-potential]], [[molecular-dynamics-integration]], [[glossary]]
- Assessment: [[exam-coverage]]
