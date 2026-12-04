---
title: "Molecular Dynamics Integration, Timesteps & Ensembles"
last_updated: 2026-10-01
sources:
  - raw/lectures/L02_molecular_dynamics.md
  - raw/labs/Lab01_argon_md.md
  - raw/exams/Mock_Exam_2026.md
---

# Molecular Dynamics Integration, Timesteps & Ensembles

## Newton's Equations & Velocity Verlet
Classical molecular dynamics (MD) propagates atomic trajectories $\mathbf{r}_i(t)$ by numerically integrating Newton's second law $\mathbf{F}_i = -\nabla_i V = m_i \mathbf{a}_i$, where $V$ is the force-field potential energy surface (see [[lennard-jones-potential]]) `[raw/lectures/L02_molecular_dynamics.md, Slide 1–4]` `[ESTABLISHED]`.

The **Velocity Verlet** integrator updates coordinates and velocities synchronously `[raw/lectures/L02_molecular_dynamics.md, Slide 1–4]` `[ESTABLISHED]`:
1. $\mathbf{r}(t + \Delta t) = \mathbf{r}(t) + \mathbf{v}(t)\Delta t + \frac{1}{2}\mathbf{a}(t)\Delta t^2$
2. Evaluate new forces $\mathbf{F}(t + \Delta t)$ and accelerations $\mathbf{a}(t + \Delta t)$
3. $\mathbf{v}(t + \Delta t) = \mathbf{v}(t) + \frac{1}{2}[\mathbf{a}(t) + \mathbf{a}(t + \Delta t)]\Delta t$

Because Velocity Verlet is **time-reversible** and **symplectic**, it avoids systematic long-term energy drift in NVE simulations provided the integration timestep $\Delta t$ is sufficiently small `[raw/lectures/L02_molecular_dynamics.md, Slide 1–4]`.

## Timestep Selection ($\Delta t$) & Stability
The timestep must be short enough to resolve the fastest atomic motions in the simulated system `[raw/lectures/L02_molecular_dynamics.md, Slide 5–7]` `[ESTABLISHED]`:
- **Unconstrained all-atom biomolecular MD:** Fastest motions are O–H and C–H covalent bond stretches (period $\sim 10\text{ fs}$), requiring $\Delta t \le 1\text{ fs}$ `[raw/lectures/L02_molecular_dynamics.md, Slide 5–7]`.
- **Constrained hydrogen bonds:** Fixing covalent hydrogen bond lengths via **LINCS** or **SHAKE** removes the fastest vibrational modes, enabling $\Delta t = 2\text{ fs}$ `[raw/lectures/L02_molecular_dynamics.md, Slide 5–7]`.
- **Numerical instability:** Excessively large $\Delta t$ causes integration failure ("LINCS warnings", energy explosion, or NaN coordinates), as demonstrated empirically at $\Delta t = 20\text{ fs}$ in [[lab01-argon-md]] `[raw/lectures/L02_molecular_dynamics.md, Slide 5–7]` `[raw/labs/Lab01_argon_md.md]`.

## Periodic Boundary Conditions (PBC) & Minimum Image Convention
To mimic a bulk fluid without artificial vacuum interfaces, the simulation box of edge length $L$ is tiled infinitely in all directions using **periodic boundary conditions (PBC)** `[raw/lectures/L02_molecular_dynamics.md, Slide 8–10]` `[ESTABLISHED]`. Under the **minimum image convention**, each atom interacts only with the closest periodic image of every other atom, which strictly requires the non-bonded cutoff radius to satisfy:

$$r_c < \frac{L}{2}$$

If $r_c \ge L/2$, an atom could interact with multiple periodic images of the same neighbour or with its own image. In [[lab01-argon-md]], a cubic box of $L = 3.0\text{ nm}$ uses $r_c = 1.0\text{ nm} < 1.5\text{ nm}$ `[raw/labs/Lab01_argon_md.md]`.

## Thermodynamic Ensembles
Lecture 2 contrasts three standard simulation ensembles `[raw/lectures/L02_molecular_dynamics.md, Slide 8–10]` `[ESTABLISHED]`:

| Ensemble | Conserved / Controlled Quantities | Control Mechanism | Typical Role |
| :--- | :--- | :--- | :--- |
| **NVE** (microcanonical) | $N, V, E$ | None (Hamiltonian dynamics) | Verifying integrator stability and energy conservation |
| **NVT** (canonical) | $N, V, T$ | Thermostat (e.g., velocity rescaling, Langevin) | Thermal equilibration and constant-volume sampling (used in [[lab01-argon-md]]) |
| **NPT** (isothermal–isobaric) | $N, P, T$ | Thermostat + barostat | Density equilibration and laboratory-condition production MD |

## Assessment Alignment
- Directly tested in [[Mock_Exam_2026]] Q2(1) (bond constraints for $\Delta t = 2\text{ fs}$) and Q2(2) ($r_c < L/2$ under PBC) — full mapping in [[exam-coverage]].

## See Also
- [[lennard-jones-potential]] — Potential energy function differentiated to compute $\mathbf{F}_i$.
- [[lab01-argon-md]] — Hands-on timestep stability and NVT simulation of liquid Argon.
- [[glossary]] — Canonical definitions of `Velocity Verlet`, `Periodic Boundary Conditions`, and `Thermodynamic Ensembles`.
- [[L02_molecular_dynamics]] | [[exam-coverage]]
