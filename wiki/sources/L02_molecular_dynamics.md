---
title: "Lecture 2: Molecular Dynamics Integration & Ensembles"
type: lecture
path: raw/lectures/L02_molecular_dynamics.md
date: 2026-09-28
topics:
  - "[[molecular-dynamics-integration]]"
---

# Source Summary: Lecture 2 — Molecular Dynamics Integration & Ensembles

- **Source file:** `raw/lectures/L02_molecular_dynamics.md`
- **Delivery date:** 2026-09-28
- **Associated practical:** [[lab01-argon-md]]

## Key Concepts Covered
- **Newton's equations & Velocity Verlet (Slides 1–4):** Integrates $\mathbf{F}_i = -\nabla_i V = m_i\mathbf{a}_i$ via synchronous position and velocity updates. Highlights time-reversibility and symplectic property preventing long-term energy drift in NVE when $\Delta t$ is small `[raw/lectures/L02_molecular_dynamics.md, Slide 1–4]`.
- **Timestep selection (Slides 5–7):** Must resolve fastest atomic motions: $\Delta t \le 1\text{ fs}$ for unconstrained all-atom biomolecular MD (O–H / C–H stretch period ~10 fs); $\Delta t = 2\text{ fs}$ with hydrogen bond constraints (LINCS / SHAKE); overly large $\Delta t$ causes numerical instability or energy explosion `[raw/lectures/L02_molecular_dynamics.md, Slide 5–7]`.
- **Periodic boundary conditions & ensembles (Slides 8–10):** Minimum image convention requires $r_c < L/2$; contrasts NVE (integrator validation), NVT (thermostat such as velocity rescaling or Langevin), and NPT (thermostat + barostat) `[raw/lectures/L02_molecular_dynamics.md, Slide 8–10]`.

## Wiki Integration
- Synthesized into [[molecular-dynamics-integration]], linked to practical verification in [[lab01-argon-md]], and mapped against [[Mock_Exam_2026]] Q2 in [[exam-coverage]].
