# Lecture 1 Study Guide: Potential Energy & Non-Bonded Interactions

**Module:** SIM101 — Introduction to Molecular Simulation  
**Focus:** Classical force fields, the Lennard-Jones 12-6 potential, fixed partial charges, and cutoffs.

---

## 1. Big Picture: How Classical Force Fields Model Molecules

In classical molecular mechanics, we do not solve the Schrödinger equation for electrons. Instead, atoms are represented as point masses that interact through an analytical potential energy function split into two families of terms:

- **Bonded terms:** covalent bond stretching, angle bending, and dihedral torsions.
- **Non-bonded terms:** van der Waals interactions (between neutral atoms) and Coulomb electrostatics (between fixed atom-centred partial charges $q_i, q_j$).

Because non-bonded interactions act between all pairs of atoms, they dominate both the physics of molecular recognition and the computational cost of a simulation.

---

## 2. The Lennard-Jones 12-6 Potential

Van der Waals interactions between two neutral atoms separated by distance $r$ are described by the **Lennard-Jones (12-6) potential**:

$$V_{\mathrm{LJ}}(r) = 4\varepsilon \left[ \left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6} \right]$$

- The **$(\sigma/r)^{12}$ term** captures steep short-range steric repulsion when electron clouds overlap.
- The **$-(\sigma/r)^{6}$ term** captures longer-range London dispersion attraction.
- **$\varepsilon$ (kJ/mol)** is the **well depth** — it sets how strongly two atoms attract each other at equilibrium.
- **$\sigma$ (nm)** is the **zero-crossing distance** — the finite separation at which $V_{\mathrm{LJ}}(\sigma) = 0$.

### Equilibrium Distance ($r_{\min}$)

Setting the derivative $\mathrm{d}V_{\mathrm{LJ}}/\mathrm{d}r = 0$ locates the bottom of the energy well:

$$r_{\min} = 2^{1/6}\sigma \approx 1.122\,\sigma$$

At $r = r_{\min}$, the interaction energy reaches its minimum value, $V_{\mathrm{LJ}}(r_{\min}) = -\varepsilon$.

> **Common Pitfall — Do Not Confuse $\sigma$ and $r_{\min}$!**  
> Many students assume the potential minimum occurs at $r = \sigma$. Check the formula directly: plugging $r = \sigma$ into $V_{\mathrm{LJ}}(r)$ gives $4\varepsilon(1^{12} - 1^6) = 0$, **not** $-\varepsilon$. The energy minimum always lies slightly farther out, at $r_{\min} = 2^{1/6}\sigma \approx 1.122\,\sigma$.

---

## 3. Worked Example: Liquid Argon

For liquid Argon, standard Lennard-Jones parameters are $\sigma = 0.340\text{ nm}$ and $\varepsilon = 0.996\text{ kJ/mol}$.

1. **Find the equilibrium distance:**
   $$r_{\min} = 2^{1/6} \times 0.340\text{ nm} \approx 1.12246 \times 0.340\text{ nm} \approx 0.382\text{ nm}$$
2. **Evaluate the energy at $r = 0.382\text{ nm}$:**
   $$\left(\frac{\sigma}{r}\right)^6 = \left(\frac{0.340}{0.382}\right)^6 \approx 0.497$$
   $$V_{\mathrm{LJ}}(0.382\text{ nm}) \approx 4(0.996)\left(0.497^2 - 0.497\right) \approx -0.996\text{ kJ/mol} = -\varepsilon$$

Notice how $r = 0.382\text{ nm}$ sits at the bottom of the well, whereas $r = 0.340\text{ nm}$ gives zero energy, and any closer approach ($r < 0.340\text{ nm}$) becomes strongly repulsive ($V_{\mathrm{LJ}} > 0$).

---

## 4. Heteroatomic Pairs, Partial Charges & Cutoffs

- **Combining different atom types:** When atom $i$ interacts with a different atom type $j$, standard biomolecular force fields (such as AMBER and CHARMM) typically apply the **Lorentz–Berthelot combining rules**:
  $$\sigma_{ij} = \frac{1}{2}(\sigma_i + \sigma_j), \qquad \varepsilon_{ij} = \sqrt{\varepsilon_i \varepsilon_j}$$
- **Fixed partial charges:** Introductory force fields assign static partial charges to each atom and compute electrostatic energies via Coulomb's law. This omits induced electronic polarization — a good starting point for many systems, though specialized polarizable models or scaled-charge approaches are often needed for multivalent ions or strong electric fields.
- **Cutoffs:** Because $r^{-6}$ decays rapidly, Lennard-Jones interactions are truncated beyond a spherical cutoff radius (for example, $r_c = 1.0\text{ nm}$ in our liquid Argon lab) to keep simulations computationally tractable.

---

## 5. Self-Check Questions

1. **(Recall)** What physical quantities do $\sigma$ and $\varepsilon$ represent in the Lennard-Jones 12-6 potential?
2. **(Comprehension)** What is the sign of $V_{\mathrm{LJ}}(r)$ when (a) $r < \sigma$, (b) $r = \sigma$, and (c) $r > \sigma$?
3. **(Application)** An atom type has $\sigma = 0.300\text{ nm}$ and $\varepsilon = 0.500\text{ kJ/mol}$. Calculate its equilibrium pair distance $r_{\min}$ and its potential energy at $r = r_{\min}$.
4. **(Analysis)** Why can a fixed-charge force field struggle to accurately describe a divalent ion such as $\mathrm{Mg}^{2+}$ in an active site or narrow ion channel?

<details>
<summary><strong>Show Answers</strong></summary>

1. $\sigma$ is the finite distance where $V_{\mathrm{LJ}}(r) = 0$ (related to effective atomic diameter), and $\varepsilon$ is the depth of the attractive potential well ($V_{\mathrm{LJ}}(r_{\min}) = -\varepsilon$).
2. (a) Positive (repulsive) for $r < \sigma$; (b) zero at $r = \sigma$; (c) negative (attractive) for $r > \sigma$, approaching $0$ from below as $r \to \infty$.
3. $r_{\min} = 2^{1/6} \times 0.300\text{ nm} \approx 0.337\text{ nm}$, and $V_{\mathrm{LJ}}(r_{\min}) = -\varepsilon = -0.500\text{ kJ/mol}$.
4. A divalent ion produces a strong local electric field that distorts the electron clouds of surrounding water molecules and protein groups (induced electronic polarization). Fixed partial charges cannot respond dynamically to this field, which can distort binding energies and transport rates.

</details>
