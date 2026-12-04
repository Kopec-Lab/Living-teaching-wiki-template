# Synthetic Reference Notes: Non-Bonded Interaction Potentials

*Author: Demo Reference (2025) · Synthetic excerpt for template illustration*

## §2.1 Stationary Point of the Lennard-Jones 12-6 Potential
Setting the derivative $\mathrm{d}V_{\mathrm{LJ}}/\mathrm{d}r = 0$ for $V_{\mathrm{LJ}}(r) = 4\varepsilon[(\sigma/r)^{12} - (\sigma/r)^6]$ yields:

$$r_{\min} = 2^{1/6}\sigma \approx 1.12246\,\sigma$$

At $r = r_{\min}$, the potential reaches its minimum value $V_{\mathrm{LJ}}(r_{\min}) = -\varepsilon$, whereas at $r = \sigma$ the potential crosses zero ($V_{\mathrm{LJ}}(\sigma) = 0$).

## §2.2 Combining Rules for Heteroatomic Pairs
For interactions between distinct atom types $i$ and $j$, standard biomolecular force fields (e.g., AMBER, CHARMM) commonly apply the Lorentz–Berthelot combining rules:
- $\sigma_{ij} = \frac{1}{2}(\sigma_i + \sigma_j)$
- $\varepsilon_{ij} = \sqrt{\varepsilon_i \varepsilon_j}$

## §2.3 Beyond Fixed Partial Charges
Fixed-charge force fields neglect induced electronic polarization, which can cause systematic errors for multivalent ions, strong electric fields, and ion-channel conductance. Polarizable models (such as Drude oscillator or AMOEBA force fields) or Electronic Continuum Correction (ECC) charge scaling address this limitation at additional computational or parameterization cost.
