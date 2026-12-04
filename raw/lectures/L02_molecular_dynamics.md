# Lecture 2: Molecular Dynamics Integration & Ensembles (SIM101 — Synthetic Demo)

*Date: 2026-09-28*

## Slide 1–4: Newton's Equations & Velocity Verlet
Molecular dynamics propagates atomic coordinates $\mathbf{r}_i(t)$ by numerically integrating Newton's second law $\mathbf{F}_i = -\nabla_i V = m_i \mathbf{a}_i$.

The **Velocity Verlet** algorithm updates positions and velocities synchronously:
1. $\mathbf{r}(t + \Delta t) = \mathbf{r}(t) + \mathbf{v}(t)\Delta t + \frac{1}{2}\mathbf{a}(t)\Delta t^2$
2. Compute new forces $\mathbf{F}(t + \Delta t)$ and accelerations $\mathbf{a}(t + \Delta t)$
3. $\mathbf{v}(t + \Delta t) = \mathbf{v}(t) + \frac{1}{2}[\mathbf{a}(t) + \mathbf{a}(t + \Delta t)]\Delta t$

Velocity Verlet is time-reversible and symplectic, preventing systematic long-term energy drift in NVE simulations when $\Delta t$ is sufficiently small.

## Slide 5–7: Choosing the Timestep ($\Delta t$)
The integration timestep must resolve the fastest atomic vibrations:
- Unconstrained all-atom biomolecular MD (O–H / C–H stretch period ~10 fs): $\Delta t \le 1\text{ fs}$.
- With covalent hydrogen bond constraints (e.g., LINCS / SHAKE): $\Delta t = 2\text{ fs}$.
- Choosing $\Delta t$ too large causes numerical instability ("LINCS warnings" or energy explosion).

## Slide 8–10: Periodic Boundary Conditions & Ensembles
To approximate a bulk fluid without surface artifacts, systems are placed in a box replicated infinitely via **periodic boundary conditions (PBC)** using the minimum image convention (requiring $r_c < L/2$).

- **NVE** (microcanonical): constant particles, volume, energy — useful for checking integrator stability.
- **NVT** (canonical): constant temperature via a thermostat (e.g., velocity rescaling / Langevin).
- **NPT** (isothermal–isobaric): constant temperature and pressure via thermostat + barostat.
