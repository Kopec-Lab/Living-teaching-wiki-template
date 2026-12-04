---
title: "Lab 1: Energy Minimization & Short MD of Liquid Argon"
type: lab
path: raw/labs/Lab01_argon_md.md
date: 2026-09-30
topics:
  - "[[lennard-jones-potential]]"
  - "[[molecular-dynamics-integration]]"
---

# Source Summary: Lab 1 — Energy Minimization & Short MD of Liquid Argon

- **Source file:** `raw/labs/Lab01_argon_md.md`
- **Software stack:** Python 3.11 + OpenMM 8.x (or GROMACS 2024+) `[raw/labs/Lab01_argon_md.md]`
- **Lab wiki article:** [[lab01-argon-md]]

## Summary of Protocol & Benchmarks
- **System:** 256 Lennard-Jones Argon atoms ($\sigma = 0.340\text{ nm}$, $\varepsilon = 0.996\text{ kJ/mol}$) in a $3.0 \times 3.0 \times 3.0\text{ nm}$ cubic periodic box with cutoff $r_c = 1.0\text{ nm} < L/2 = 1.5\text{ nm}$ `[raw/labs/Lab01_argon_md.md]`.
- **Workflow:** Steepest-descent energy minimization ($F_{\max} < 100\text{ kJ mol}^{-1}\text{ nm}^{-1}$), 100 ps NVT simulation at $94.4\text{ K}$ with $\Delta t = 2\text{ fs}$, and 5 ps timestep stress tests at $\Delta t = 5\text{ fs}$ and $20\text{ fs}$ `[raw/labs/Lab01_argon_md.md]`.
- **Expected outcomes:** Minimized potential energy in $-1,450$ to $-1,550\text{ kJ/mol}$; first peak of Argon radial distribution function $g(r)$ near $0.37\text{–}0.38\text{ nm}$ (consistent with $r_{\min} = 2^{1/6}\sigma \approx 0.382\text{ nm}$); energy divergence / NaN coordinates at $\Delta t = 20\text{ fs}$ `[raw/labs/Lab01_argon_md.md]`.

## Cross-Source Notes
- Independently corroborates $r_{\min} = 2^{1/6}\sigma \approx 0.382\text{ nm}$ from [[Ref_Nonbonded_Notes]], reinforcing [[contradictions]] entry `C001` against Lecture 1 Slide 7.
- Directly addresses ILO3 in [[exam-coverage]].
