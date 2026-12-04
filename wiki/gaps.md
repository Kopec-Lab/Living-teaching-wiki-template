# SIM101 Gaps & Improvement Backlog

## High Priority (MUST-FIX before next delivery)

### 1. Fix `r_min = 2^(1/3) sigma` typo on Lecture 1 Slide 7
- **Trigger:** Detected via cross-source check (`[[contradictions#C001]]`).
- **Action:** Correct Slide 7 of `raw/lectures/L01_potential_energy.md` to $r_{\min} = 2^{1/6}\sigma \approx 1.122\sigma$.
- **Affected pages:** [[lennard-jones-potential]], [[L01_potential_energy]]

### 2. Add Lorentz–Berthelot combining rules to Lecture 1
- **Trigger:** Examined directly in Mock Exam 2026 Q1(2) (`[[Mock_Exam_2026]]`) and asked about by 4 students in Week 1 Live Poll (`[[Poll_W01]]`, Q3 Theme 2), yet completely absent from `raw/lectures/L01_potential_energy.md`. Currently defined only in `raw/papers/ref_nonbonded_notes.md` (§2.2).
- **Action:** Add 1 slide and a 2-minute worked heteroatomic pair calculation to Lecture 1.
- **Affected pages:** [[lennard-jones-potential]], [[exam-coverage]]

## Medium Priority (SHOULD-ADD)

### 3. Visual callout distinguishing $\sigma$ vs. $r_{\min}$
- **Trigger:** In [[Poll_W01]] Q1, **58% (14/24)** of students incorrectly answered that $V_{\mathrm{LJ}}(\sigma) = -\varepsilon$, and 9/15 muddiest-point responses cited confusion between $\sigma$ and $r_{\min}$.
- **Action:** Add an annotated Lennard-Jones curve highlighting both $(\sigma, 0)$ and $(r_{\min}, -\varepsilon)$ side by side before Slide 8's worked example.
- **Affected pages:** [[lennard-jones-potential]], [[L01_potential_energy_summary]]

## Low Priority / Potential Additions

### 4. Brief outlook on polarizable force fields & charge scaling
- **Trigger:** Student curiosity in [[Poll_W01]] (Q3 Theme 3) and `[[contradictions#C002]]`.
- **Action:** Add an optional 1-slide pointer to Drude/AMOEBA and Electronic Continuum Correction (ECC) without increasing exam scope.
