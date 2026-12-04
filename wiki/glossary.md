# SIM101 Glossary

Canonical single-source-of-truth definitions listed alphabetically.

---

## C

### Cut-off radius
- **Definition:** The maximum interatomic distance $r_c$ beyond which short-range non-bonded interactions (such as Lennard-Jones pairs) are truncated to reduce computational cost.
- **Units:** nm (or Å)
- **Sources:** `[raw/lectures/L01_potential_energy.md, Slide 9–10]`, `[raw/lectures/L02_molecular_dynamics.md, Slide 8–10]`
- **Related terms:** [[lennard-jones-potential]], [[molecular-dynamics-integration]]
- **Common confusion:** Setting $r_c \ge L/2$ violates the minimum image convention under periodic boundary conditions, causing an atom to interact with multiple periodic images of the same partner.

## F

### Fixed-charge force field
- **Definition:** A classical molecular mechanics energy function in which each atom carries a static, time-independent partial charge $q_i$ and electronic degrees of freedom are not modelled explicitly.
- **Units:** Elementary charge $e$ (for $q_i$)
- **Sources:** `[raw/lectures/L01_potential_energy.md, Slide 1–3, 9–10]`, `[raw/papers/ref_nonbonded_notes.md, §2.3]`
- **Related terms:** [[lennard-jones-potential]]
- **`[SIMPLIFIED]`:** Omits induced electronic polarization; see [[contradictions#C002]] and polarizable/charge-scaled extensions (`Drude`, `AMOEBA`, `ECC`).

## L

### Lennard-Jones potential
- **Definition:** A pairwise potential energy model for neutral van der Waals interactions, $V_{\mathrm{LJ}}(r) = 4\varepsilon[(\sigma/r)^{12} - (\sigma/r)^6]$, combining steep short-range Pauli repulsion ($r^{-12}$) with longer-range London dispersion attraction ($-r^{-6}$).
- **Units:** $\varepsilon$ in kJ/mol (or kcal/mol); $\sigma$ and $r$ in nm (or Å)
- **Sources:** `[raw/lectures/L01_potential_energy.md, Slide 4–7]`, `[raw/papers/ref_nonbonded_notes.md, §2.1]`
- **Related terms:** [[lennard-jones-potential]], [[lab01-argon-md]]
- **Common confusion:** $\sigma$ is the zero-crossing distance where $V_{\mathrm{LJ}}(\sigma) = 0$, NOT the equilibrium minimum distance $r_{\min} = 2^{1/6}\sigma \approx 1.122\sigma$. Confirmed in [[Poll_W01]] (58% of respondents conflated $\sigma$ and $r_{\min}$).

## P

### Periodic boundary conditions
- **Definition:** Boundary condition in which a finite simulation box is replicated infinitely in all three spatial dimensions so that atoms leaving one face re-enter through the opposite face, eliminating artificial vacuum interfaces.
- **Sources:** `[raw/lectures/L02_molecular_dynamics.md, Slide 8–10]`, `[raw/labs/Lab01_argon_md.md]`
- **Related terms:** [[molecular-dynamics-integration]], [[lab01-argon-md]]

## T

### Timestep
- **Definition:** The discrete time increment $\Delta t$ used to advance atomic positions and velocities during numerical integration of Newton's equations of motion.
- **Units:** fs (femtoseconds; $1\text{ fs} = 10^{-15}\text{ s}$)
- **Sources:** `[raw/lectures/L02_molecular_dynamics.md, Slide 5–7]`, `[raw/labs/Lab01_argon_md.md]`
- **Related terms:** [[molecular-dynamics-integration]], [[lab01-argon-md]]
- **Common confusion:** Increasing $\Delta t$ speeds up wall-clock sampling, but exceeding the stability limit set by the fastest molecular vibrations causes rapid energy blow-up.

## V

### Velocity Verlet algorithm
- **Definition:** A second-order, time-reversible, symplectic numerical integrator that updates atomic positions and velocities synchronously at each timestep $\Delta t$ using forces evaluated at $t$ and $t + \Delta t$.
- **Sources:** `[raw/lectures/L02_molecular_dynamics.md, Slide 1–4]`
- **Related terms:** [[molecular-dynamics-integration]], [[lab01-argon-md]]
