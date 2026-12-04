---
title: "Week 1 Live Poll — Non-Bonded Potentials"
type: poll-session
path: raw/polls/W01_live_poll.md
date: 2026-09-21
associated_lecture: raw/lectures/L01_potential_energy.md
n_respondents: 24
topics:
  - "[[lennard-jones-potential]]"
---

# Source Summary: Week 1 Live Poll (`SIM101`)

- **Source file:** `raw/polls/W01_live_poll.md` (anonymized aggregate export; zero personally identifiable student data)
- **Associated lecture:** [[L01_potential_energy]]
- **Peak respondents:** $n = 24$ (open-text Q3: $n = 15$) `[raw/polls/W01_live_poll.md]`

## Question-by-Question Analysis

### Q1 — Value of $V_{\mathrm{LJ}}(r)$ at $r = \sigma$ (Multiple Choice, $n = 24$)
| Option | Responses | Share | Assessment |
| :--- | :---: | :---: | :--- |
| A) $-\varepsilon$ (minimum energy) | 14 | 58% | **Dominant misconception** — conflates $\sigma$ with $r_{\min}$ |
| B) $0$ (zero-crossing point) | 9 | 38% | **Correct** |
| C) $+\varepsilon$ | 1 | 4% | Minor confusion on sign |

### Q2 — Biggest physical approximation in a classical force field (Word Cloud)
- Top aggregate terms: `no electrons` (11), `fixed charges` (7), `rigid bonds` (4), `no polarization` (2) `[raw/polls/W01_live_poll.md]`.
- **Diagnostic readout:** The cohort generally grasps that classical force fields omit explicit electrons and dynamic polarization.

### Q3 — Muddiest point (Anonymized open-text themes, $n = 15$)
1. **$\sigma$ vs. $r_{\min}$ confusion (9/15):** Uncertainty why the worked Argon example used $r = 0.382\text{ nm}$ instead of $\sigma = 0.340\text{ nm}$ `[raw/polls/W01_live_poll.md]`.
2. **Heteroatomic combining rules (4/15):** Asked how $\sigma$ and $\varepsilon$ combine for distinct atom types (e.g., C–O) — directly flags an unaddressed exam skill (`[[Mock_Exam_2026]]` Q1(2)) `[raw/polls/W01_live_poll.md]`.
3. **Limits of fixed charges (2/15):** Curious whether fixed partial charges fail for ions or polarizable environments — connects to [[contradictions]] `C002` `[raw/polls/W01_live_poll.md]`.

## Pedagogical Actions Logged
- Embedded Q1 misconception statistics into [[lennard-jones-potential]] and added an explicit pitfall box in [[L01_potential_energy_summary]].
- Logged combining-rules lecture omission (High Priority) and annotated LJ diagram (Medium Priority) in [[gaps]].
