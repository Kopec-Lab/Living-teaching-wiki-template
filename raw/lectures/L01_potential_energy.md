# Lecture 1: Potential Energy & Non-Bonded Interactions (SIM101 — Synthetic Demo)

*Date: 2026-09-21*

## Slide 1–3: Potential Energy Surfaces in Classical Force Fields
In classical molecular mechanics, atoms are represented as point masses carrying fixed partial charges rather than explicit electrons. The total potential energy is written as a sum of bonded (bonds, angles, dihedrals) and non-bonded (van der Waals and electrostatic) terms.

## Slide 4–7: The Lennard-Jones 12-6 Potential
Van der Waals interactions between neutral non-bonded atoms at distance $r$ are modelled with the Lennard-Jones (12-6) potential:

$$V_{\mathrm{LJ}}(r) = 4\varepsilon \left[ \left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6} \right]$$

- $\varepsilon$ (kJ/mol): depth of the potential well (interaction strength).
- $\sigma$ (nm): finite distance at which $V_{\mathrm{LJ}}(r) = 0$.
- The potential reaches its minimum $V_{\mathrm{LJ}}(r_{\min}) = -\varepsilon$ at $r_{\min} = 2^{1/3}\sigma$. *(Note: intentional synthetic typo planted to demonstrate `CRITICAL` contradiction detection in `wiki/contradictions.md`!)*

### Worked Example (Slide 8)
For liquid Argon ($\sigma = 0.340\text{ nm}$, $\varepsilon = 0.996\text{ kJ/mol}$) at $r = 0.382\text{ nm}$:
- $(\sigma / r)^6 = (0.340 / 0.382)^6 \approx 0.497$
- $V_{\mathrm{LJ}}(0.382\text{ nm}) \approx 4(0.996)(0.497^2 - 0.497) \approx -0.996\text{ kJ/mol}$.

## Slide 9–10: Fixed Partial Charges & Cutoffs
Electrostatic interactions follow Coulomb's law using fixed atom-centred partial charges $q_i, q_j$. In this introductory lecture, we omit electronic polarization and use a simple spherical cutoff radius $r_c = 1.0\text{ nm}$ for Lennard-Jones interactions.

*Speaker notes (Slide 10):* Remind students that $\sigma$ is the zero-crossing distance, NOT the energy minimum; they almost always mix these two up in class.
