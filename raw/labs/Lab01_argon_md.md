# Lab 1: Energy Minimization & Short MD of Liquid Argon (SIM101 — Synthetic Demo)

*Date: 2026-09-30 · Software: Python 3.11 + OpenMM 8.x (or GROMACS 2024+)*

## Objective
Set up a cubic periodic box ($L = 3.0\text{ nm}$) containing 256 Lennard-Jones Argon atoms ($\sigma = 0.340\text{ nm}$, $\varepsilon = 0.996\text{ kJ/mol}$), perform energy minimization, run a 100 ps NVT simulation at $T = 94.4\text{ K}$, and test numerical stability across timesteps ($\Delta t = 2\text{ fs}, 5\text{ fs}, 20\text{ fs}$).

## Protocol Summary
1. Initialize 256 Argon atoms on a perturbed cubic lattice inside a $3.0 \times 3.0 \times 3.0\text{ nm}$ periodic box.
2. Apply Lennard-Jones cutoff $r_c = 1.0\text{ nm}$ (verify $r_c < L/2 = 1.5\text{ nm}$).
3. Run steepest-descent energy minimization until maximum force $F_{\max} < 100\text{ kJ mol}^{-1}\text{ nm}^{-1}$.
4. Run Velocity Verlet / Langevin NVT dynamics at $94.4\text{ K}$ for 100 ps with $\Delta t = 2\text{ fs}$.
5. Repeat short 5 ps tests at $\Delta t = 5\text{ fs}$ and $\Delta t = 20\text{ fs}$ and plot potential energy vs. time.

## Expected Outputs
- Minimized potential energy converges smoothly to approximately $-1,450$ to $-1,550\text{ kJ/mol}$ for 256 atoms.
- First peak of the Argon radial distribution function $g(r)$ appears near $r \approx 0.37\text{–}0.38\text{ nm}$ (close to $r_{\min} = 2^{1/6}\sigma \approx 0.382\text{ nm}$).
- At $\Delta t = 20\text{ fs}$, energy conservation breaks down and the simulation diverges with NaN coordinates.
