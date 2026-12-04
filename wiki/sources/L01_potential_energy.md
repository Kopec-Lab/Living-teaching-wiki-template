---
title: "Lecture 1: Potential Energy & Non-Bonded Interactions"
type: lecture
path: raw/lectures/L01_potential_energy.md
date: 2026-09-21
topics:
  - "[[lennard-jones-potential]]"
---

# Source Summary: Lecture 1 — Potential Energy & Non-Bonded Interactions

- **Source file:** `raw/lectures/L01_potential_energy.md`
- **Delivery date:** 2026-09-21
- **Accompanying live poll:** [[Poll_W01]]
- **Student handout:** [[L01_potential_energy_summary]]

## Key Concepts Covered
- **Classical potential energy surfaces (Slides 1–3):** Point-mass atoms carrying fixed partial charges; total energy partitioned into bonded (bonds, angles, dihedrals) and non-bonded (van der Waals, electrostatic) terms `[raw/lectures/L01_potential_energy.md, Slide 1–3]`.
- **Lennard-Jones 12-6 potential (Slides 4–7):** Defines $V_{\mathrm{LJ}}(r) = 4\varepsilon[(\sigma/r)^{12} - (\sigma/r)^6]$, well depth $\varepsilon$ (kJ/mol), and zero-crossing distance $\sigma$ (nm) `[raw/lectures/L01_potential_energy.md, Slide 4–7]`.
- **Worked Argon example (Slide 8):** Evaluates liquid Argon ($\sigma = 0.340\text{ nm}$, $\varepsilon = 0.996\text{ kJ/mol}$) at $r = 0.382\text{ nm}$, obtaining $(\sigma/r)^6 \approx 0.497$ and $V_{\mathrm{LJ}}(0.382\text{ nm}) \approx -0.996\text{ kJ/mol}$ `[raw/lectures/L01_potential_energy.md, Slide 8]`.
- **Fixed partial charges & cutoffs (Slides 9–10):** Coulomb interactions with static partial charges; omits electronic polarization `[SIMPLIFIED]` and introduces a spherical Lennard-Jones cutoff $r_c = 1.0\text{ nm}$ `[raw/lectures/L01_potential_energy.md, Slide 9–10]`.

## Quality & Audit Flags
- **CRITICAL contradiction (`C001`):** Slide 7 writes $r_{\min} = 2^{1/3}\sigma$, contradicting `[[Ref_Nonbonded_Notes]]` ($2^{1/6}\sigma$), `[[Lab01_argon_md]]`, and Lecture 1's own Slide 8 worked example (`0.382 nm` $= 2^{1/6} \times 0.340\text{ nm}$). Tagged `[DISPUTED: see C001 in contradictions.md]` in [[lennard-jones-potential]] and logged in [[contradictions]].
- **Coverage gap:** Does not cover Lorentz–Berthelot combining rules for heteroatomic pairs, which are examined in [[Mock_Exam_2026]] Q1(2) and requested in [[Poll_W01]] Q3 (logged in [[gaps]]).
- **Pedagogical simplification (`C002`):** Electronic polarization intentionally omitted for Week 1; tracked in [[contradictions]].
