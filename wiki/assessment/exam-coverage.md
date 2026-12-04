# SIM101 Assessment & ILO Coverage Matrix

Maps the Intended Learning Outcomes from [[Syllabus_SIM101]] against lectures, practicals, formative polling, and [[Mock_Exam_2026]].

## ILO Alignment Table

| ILO | Learning Outcome Summary | Taught In | Practised / Checked In | Examined In (`Mock_Exam_2026`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ILO1** | Classical non-bonded potentials (LJ & Coulomb) | [[L01_potential_energy]], [[Ref_Nonbonded_Notes]] | [[Poll_W01]], [[lab01-argon-md]] | Q1(1) (5 marks), Q1(2) (10 marks) | **Gaps / Errors** — see alerts below |
| **ILO2** | Numerical integration, timesteps, PBC, ensembles | [[L02_molecular_dynamics]] | [[lab01-argon-md]] | Q2(1) (8 marks), Q2(2) (7 marks) | **Covered** |
| **ILO3** | Execute, troubleshoot, and interpret atomistic MD | [[L02_molecular_dynamics]] | [[lab01-argon-md]] | Practical Lab Portfolio (50% module mark) | **Covered** |

## Mock Exam 2026 Question-Level Audit

### Question 1 (15 marks) — Non-Bonded Potentials (`[[lennard-jones-potential]]`)
- **Q1(1) — Define $\sigma$, $\varepsilon$, and relation between $\sigma$ and $r_{\min}$ (5 marks):**
  - *Risk 1 (CRITICAL):* Lecture 1 Slide 7 currently prints $r_{\min} = 2^{1/3}\sigma$ instead of $2^{1/6}\sigma$ (`[[contradictions]]` `C001`). Must fix before students revise from slides.
  - *Risk 2 (Pedagogical):* 58% of students confused $\sigma$ with $r_{\min}$ in [[Poll_W01]] Q1. Mitigated in [[L01_potential_energy_summary]] and queued for slide diagram in [[gaps]].
- **Q1(2) — Lorentz–Berthelot combining rules & $V_{\mathrm{LJ}}$ calculation (10 marks):**
  - *Risk 3 (High-Priority Coverage Gap):* Combining rules are **not taught in Lecture 1** (`raw/lectures/L01_potential_energy.md`) and currently appear only in optional reference notes (`[[Ref_Nonbonded_Notes]]`, §2.2). Flagged in [[gaps]] as MUST-FIX before next delivery.

### Question 2 (15 marks) — Molecular Dynamics Integration (`[[molecular-dynamics-integration]]`)
- **Q2(1) — Why $\Delta t = 2\text{ fs}$ requires bond-length constraints (8 marks):**
  - Fully covered in [[L02_molecular_dynamics]] (Slides 5–7) and reinforced via timestep divergence tests in [[lab01-argon-md]].
- **Q2(2) — Why $r_c < L/2$ under periodic boundary conditions (7 marks):**
  - Fully covered in [[L02_molecular_dynamics]] (Slides 8–10) and checked numerically ($1.0\text{ nm} < 1.5\text{ nm}$) in [[lab01-argon-md]].

## Related Pages
- [[overview]] | [[gaps]] | [[contradictions]] | [[Mock_Exam_2026]]
