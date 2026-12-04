# SIM101 Contradictions Log

Summary statistics:
- Total: 2 (CRITICAL: 1, IMPORTANT: 0, MINOR: 0, PEDAGOGICAL: 1)
- Open: 2 | Resolved: 0 | Won't-fix: 0

## Open — CRITICAL

### [ID: C001] [CRITICAL] Incorrect exponent for Lennard-Jones equilibrium distance in Lecture 1
- **Date logged:** 2026-10-01
- **Status:** OPEN
- **Category:** values
- **Source A:** `[raw/lectures/L01_potential_energy.md, Slide 4–7]` states: `"The potential reaches its minimum V_LJ(r_min) = -epsilon at r_min = 2^(1/3) sigma."`
- **Source B:** `[raw/papers/ref_nonbonded_notes.md, §2.1]` states: `"r_min = 2^(1/6) sigma ≈ 1.12246 sigma"` (consistent with `[raw/labs/Lab01_argon_md.md]` and L01 Slide 8 worked example, which uses $r = 0.382\text{ nm} = 2^{1/6} \times 0.340\text{ nm}$).
- **Analysis:** Lecture 1 Slide 7 contains an algebraic typo (`1/3` instead of `1/6`). Note that $2^{1/3}\sigma \approx 1.260\sigma$ would give $r = 0.428\text{ nm}$ for Argon, contradicting the lecture's own worked example on Slide 8 (`0.382 nm`) and Lab 1's RDF peak (`0.37–0.38 nm`). Students copying the slide formula will lose marks on Mock Exam Q1.
- **Resolution:** Pending slide deck fix before next delivery.
- **Action taken:** Tagged [[lennard-jones-potential]] with `[DISPUTED: see C001 in contradictions.md]`, logged as MUST-FIX in [[gaps]], and used the verified $2^{1/6}\sigma$ relation in [[L01_potential_energy_summary]].
- **Affected wiki pages:** [[lennard-jones-potential]], [[L01_potential_energy]], [[exam-coverage]]

## Open — IMPORTANT

*(None currently open.)*

## Open — MINOR

*(None currently open.)*

## Open — PEDAGOGICAL

### [ID: C002] [PEDAGOGICAL] Omission of electronic polarization in introductory force-field treatment
- **Date logged:** 2026-10-01
- **Status:** OPEN
- **Category:** pedagogy
- **Source A:** `[raw/lectures/L01_potential_energy.md, Slide 9–10]` models electrostatics exclusively with static, fixed partial charges.
- **Source B:** `[raw/papers/ref_nonbonded_notes.md, §2.3]` notes that fixed-charge models miss induced electronic polarization, causing systematic errors for multivalent ions and ion-channel conductance unless polarizable force fields (Drude, AMOEBA) or ECC charge scaling are used.
- **Analysis:** Intentional introductory simplification appropriate for Week 1. However, two students explicitly asked about polarization limits in [[Poll_W01]] (Q3, Theme 3).
- **Resolution:** Documented as an intentional `[SIMPLIFIED]` choice; consider adding a 1-slide "Where fixed charges break down" outlook box in future deliveries.
- **Action taken:** Tagged `[SIMPLIFIED]` in [[lennard-jones-potential]] and [[glossary]].
- **Affected wiki pages:** [[lennard-jones-potential]], [[glossary]], [[Poll_W01]]

## Resolved

*(Resolved contradictions move here with resolution date and rationale; never silently delete.)*
