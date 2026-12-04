# SIM101 Operations Log

## [2026-10-01] ingest | Module Spec, Lectures 1–2, Lab 1, Reference Notes & Mock Exam
- Sources: `raw/module_specs/SIM101_syllabus.md`, `raw/lectures/L01_potential_energy.md`, `raw/lectures/L02_molecular_dynamics.md`, `raw/labs/Lab01_argon_md.md`, `raw/papers/ref_nonbonded_notes.md`, `raw/exams/Mock_Exam_2026.md`
- Created: `wiki/overview.md`, `wiki/sources/Syllabus_SIM101.md`, `wiki/sources/L01_potential_energy.md`, `wiki/sources/L02_molecular_dynamics.md`, `wiki/sources/Lab01_argon_md.md`, `wiki/sources/Ref_Nonbonded_Notes.md`, `wiki/sources/Mock_Exam_2026.md`, `wiki/topics/lennard-jones-potential.md`, `wiki/topics/molecular-dynamics-integration.md`, `wiki/labs/lab01-argon-md.md`, `wiki/assessment/exam-coverage.md`
- Contradictions logged: `C001` (CRITICAL — `r_min = 2^(1/3) sigma` typo on L01 slide 7 vs `2^(1/6) sigma` in reference notes & Lab 1), `C002` (PEDAGOGICAL — fixed-charge omission of electronic polarization)
- Gaps logged: Missing Lorentz–Berthelot combining rules in L01 despite being tested in Mock Exam Q1.

## [2026-10-01] ingest | Week 1 Live Poll Session
- Source: `raw/polls/W01_live_poll.md`
- Created: `wiki/sources/Poll_W01.md`
- Updated: `wiki/topics/lennard-jones-potential.md` (added live-poll misconceptions: 58% confused sigma with r_min), `wiki/gaps.md` (promoted combining rules and sigma vs r_min visual callout to HIGH priority)

## [2026-10-01] student-summary | Generated student summary for L01
- Created: `wiki/student/L01_potential_energy_summary.md`
- Notes: Stripped internal wiki tags and contradiction IDs; added targeted pitfall warning for sigma vs r_min based on Week 1 live poll; preserved fixed-charge introductory scope.

## [2026-10-01] lint | Structural and semantic health check
- Ran `python3 tools/lint_wiki.py` — 0 errors, 1 expected warning (open `CRITICAL` contradiction `C001` awaiting slide fix before next delivery).
