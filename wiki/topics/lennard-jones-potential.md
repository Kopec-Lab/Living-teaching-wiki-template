---
title: "Lennard-Jones 12-6 Potential & Classical Non-Bonded Interactions"
last_updated: 2026-10-01
sources:
  - raw/lectures/L01_potential_energy.md
  - raw/polls/W01_live_poll.md
  - raw/papers/ref_nonbonded_notes.md
  - raw/labs/Lab01_argon_md.md
  - raw/exams/Mock_Exam_2026.md
---

# Lennard-Jones 12-6 Potential & Classical Non-Bonded Interactions

## Overview
In classical molecular mechanics, atoms are modelled as point masses carrying fixed partial charges, and the potential energy surface is partitioned into bonded (bonds, angles, dihedrals) and non-bonded (van der Waals and electrostatic) contributions `[raw/lectures/L01_potential_energy.md, Slide 1–3]` `[ESTABLISHED]`.

## The Lennard-Jones 12-6 Potential
Pairwise van der Waals interactions between neutral non-bonded atoms separated by distance $r$ are described by the Lennard-Jones (12-6) potential `[raw/lectures/L01_potential_energy.md, Slide 4–7]` `[raw/papers/ref_nonbonded_notes.md, §2.1]` `[ESTABLISHED]`:

$$V_{\mathrm{LJ}}(r) = 4\varepsilon \left[ \left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6} \right]$$

- **$\varepsilon$ (kJ/mol):** Potential well depth, quantifying the strength of the attractive interaction `[raw/lectures/L01_potential_energy.md, Slide 4–7]`.
- **$\sigma$ (nm):** Finite separation at which $V_{\mathrm{LJ}}(\sigma) = 0$ (the zero-crossing distance) `[raw/lectures/L01_potential_energy.md, Slide 4–7]` `[raw/papers/ref_nonbonded_notes.md, §2.1]`.
- **$r_{\min}$ (nm):** Equilibrium separation where $V_{\mathrm{LJ}}(r_{\min}) = -\varepsilon$. Differentiating $\mathrm{d}V_{\mathrm{LJ}}/\mathrm{d}r = 0$ yields $r_{\min} = 2^{1/6}\sigma \approx 1.12246\,\sigma$ `[raw/papers/ref_nonbonded_notes.md, §2.1]`, which matches the first radial distribution function peak ($0.37\text{–}0.38\text{ nm}$) in liquid Argon `[raw/labs/Lab01_argon_md.md]` and Lecture 1 Slide 8's worked value $r = 0.382\text{ nm}$ `[raw/lectures/L01_potential_energy.md, Slide 8]`. **Source conflict:** Lecture 1 Slide 7 currently prints $r_{\min} = 2^{1/3}\sigma$ `[DISPUTED: see C001 in contradictions.md]`.

### Worked Example: Liquid Argon
For Argon ($\sigma = 0.340\text{ nm}$, $\varepsilon = 0.996\text{ kJ/mol}$) at $r = 0.382\text{ nm}$ `[raw/lectures/L01_potential_energy.md, Slide 8]`:
- $(\sigma / r)^6 = (0.340 / 0.382)^6 \approx 0.497$
- $V_{\mathrm{LJ}}(0.382\text{ nm}) \approx 4(0.996)(0.497^2 - 0.497) \approx -0.996\text{ kJ/mol}$

This parameter set is directly simulated in [[lab01-argon-md]].

## Heteroatomic Combining Rules
For interactions between distinct atom types $i$ and $j$, standard biomolecular force fields (e.g., AMBER, CHARMM) commonly use the **Lorentz–Berthelot combining rules** `[raw/papers/ref_nonbonded_notes.md, §2.2]` `[SINGLE-SOURCE]`:

$$\sigma_{ij} = \frac{1}{2}(\sigma_i + \sigma_j), \qquad \varepsilon_{ij} = \sqrt{\varepsilon_i \varepsilon_j}$$

> **Teaching Gap Alert:** Lorentz–Berthelot combining rules are examined directly in [[Mock_Exam_2026]] Q1(2) and were requested by 4 students in [[Poll_W01]], but are not yet covered in Lecture 1 (`[[L01_potential_energy]]`). Logged as High Priority in [[gaps]] and tracked in [[exam-coverage]].

## Fixed Partial Charges, Cutoffs & Limitations
- **Electrostatics:** Modelled via Coulomb's law with static atom-centred partial charges $q_i, q_j$ `[raw/lectures/L01_potential_energy.md, Slide 9–10]` `[SIMPLIFIED]`.
- **Electronic polarization:** Omitted in introductory lectures (`[[contradictions]]` `C002`). Reference notes highlight that fixed-charge models can suffer systematic errors for multivalent ions, strong electric fields, and ion-channel conductance, where polarizable force fields (Drude oscillator, AMOEBA) or Electronic Continuum Correction (ECC) charge scaling are used `[raw/papers/ref_nonbonded_notes.md, §2.3]`.
- **Spherical cutoff:** Lecture 1 introduces a spherical Lennard-Jones cutoff $r_c = 1.0\text{ nm}$ `[raw/lectures/L01_potential_energy.md, Slide 9–10]`, which must satisfy $r_c < L/2$ under periodic boundary conditions (see [[molecular-dynamics-integration]]).

## Student Misconceptions (Formative Evidence)
From [[Poll_W01]] ($n = 24$, delivered 2026-09-21):
- **$\sigma$ vs. $r_{\min}$ conflation:** **58% (14/24)** of respondents answered that $V_{\mathrm{LJ}}(\sigma) = -\varepsilon$, while only **38% (9/24)** correctly selected $0$ `[raw/polls/W01_live_poll.md, Q1]`. Nine of 15 open-text muddiest-point responses specifically asked why the Argon example used $r = 0.382\text{ nm}$ rather than $0.340\text{ nm}$ `[raw/polls/W01_live_poll.md, Q3]`.
- **Remediation:** Addressed explicitly with a pitfall box in [[L01_potential_energy_summary]] and queued for a visual diagram addition in [[gaps]].

## See Also
- [[molecular-dynamics-integration]] — How forces derived from $V(r)$ are integrated in time and bounded via PBC.
- [[lab01-argon-md]] — Practical simulation of 256 Lennard-Jones Argon atoms.
- [[glossary]] — Canonical definitions of `Lennard-Jones 12-6 Potential`, `Lorentz–Berthelot Combining Rules`, and `Cutoff Radius`.
- [[contradictions]] (`C001`, `C002`) | [[gaps]] | [[exam-coverage]]
