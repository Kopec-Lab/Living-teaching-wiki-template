---
title: "Reference Notes: Non-Bonded Interaction Potentials (Demo Reference, 2025)"
type: paper
path: raw/papers/ref_nonbonded_notes.md
date: 2025-01-01
topics:
  - "[[lennard-jones-potential]]"
---

# Source Summary: Reference Notes — Non-Bonded Interaction Potentials

- **Source file:** `raw/papers/ref_nonbonded_notes.md`
- **Author / Year:** Demo Reference (2025) — synthetic excerpt for template demonstration

## Key Technical Points
- **§2.1 Stationary point of Lennard-Jones 12-6:** Solving $\mathrm{d}V_{\mathrm{LJ}}/\mathrm{d}r = 0$ gives $r_{\min} = 2^{1/6}\sigma \approx 1.12246\,\sigma$ where $V_{\mathrm{LJ}}(r_{\min}) = -\varepsilon$, while $V_{\mathrm{LJ}}(\sigma) = 0$ `[raw/papers/ref_nonbonded_notes.md, §2.1]`.
- **§2.2 Lorentz–Berthelot combining rules:** For heteroatomic pair $(i, j)$ in standard biomolecular force fields (e.g., AMBER, CHARMM): $\sigma_{ij} = \frac{1}{2}(\sigma_i + \sigma_j)$ and $\varepsilon_{ij} = \sqrt{\varepsilon_i \varepsilon_j}$ `[raw/papers/ref_nonbonded_notes.md, §2.2]`.
- **§2.3 Electronic polarization limits:** Fixed partial charges can yield systematic errors for multivalent ions, strong electric fields, and ion-channel conductance; addressed by polarizable force fields (Drude oscillator, AMOEBA) or Electronic Continuum Correction (ECC) charge scaling `[raw/papers/ref_nonbonded_notes.md, §2.3]`.

## Cross-Source Impact
- Exposes `CRITICAL` contradiction `C001` against Lecture 1 Slide 7 (`2^(1/3)` typo) in [[contradictions]].
- Motivates `PEDAGOGICAL` note `C002` in [[contradictions]].
- Supplies the only currently ingested definition of Lorentz–Berthelot combining rules needed for [[Mock_Exam_2026]] Q1(2) (see [[gaps]]).
