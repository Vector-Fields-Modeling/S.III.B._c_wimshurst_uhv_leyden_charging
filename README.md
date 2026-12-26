# UHV Electrostatic Charging of Leyden Jars and Dielectric Breakdown Ceiling

This component implements the transient electrostatic charging model of **100 pF borosilicate Leyden jars** driven by a multi-sector **Wimshurst generator** under ultra-high vacuum ($P = 10^{-9}\ \text{mbar}$) conditions. By eliminating atmospheric corona losses ($I_{\text{corona}} = 0$), the simulation demonstrates a quasi-linear charging ramp ($36.13\ \text{kV/s}$) that reaches the nominal spark-gap trigger at $V_0 = 50.0\ \text{kV}$ ($t_0 = 1.39\ \text{s}$) while maintaining a $30\ \text{kV}$ dielectric safety margin below the $80.0\ \text{kV}$ glass puncture threshold.

## 📊 Visual Output

The script generates a dual-axis transient plot tracking capacitor voltage $V_C(t)$ and alumina standoff leakage current $I_{\text{leak}}(t)$ from $t = 0$ up to physical dielectric failure:

* **Leyden Jar Charging Ramp $V_C(t)$:** Plots the exponential RC charging curve across 1,000 time steps, which behaves as a linear ramp of $36.13\ \text{kV/s}$ due to the large insulation time constant ($\tau_{\text{ins}} = 100.0\ \text{s}$).
* **Nominal Gap Trigger Threshold (Circle Marker):** Highlights the nominal operating point at $t_0 = 1.39\ \text{s}$ and $V_0 = 50.0\ \text{kV}$, where stored charge reaches $Q_0 = 5.0\ \mu\text{C}$, stored electrostatic energy reaches $U_0 = 125.0\ \text{mJ}$, and standoff leakage is $I_{\text{leak}} = 50.0\ \text{nA}$.
* **Dielectric Breakdown Ceiling (Cross Marker & Shaded Region):** Marks the physical termination of the charging ramp at $t = 2.24\ \text{s}$ and $V_{\text{glass}} = 80.0\ \text{kV}$ ($U = 320.0\ \text{mJ}$), shading the destructive borosilicate glass puncture regime above $80\ \text{kV}$.
* **Alumina Standoff Leakage Current (Secondary Axis):** Overlays the dash-dotted leakage profile $I_{\text{leak}}(t) = V_C(t) / R_{\text{ins}}$ across the $1.0\ \text{T}\Omega$ alumina insulators.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:**
  * *Sector Capacitance & Induced Current:* Computes single-sector capacitance $C_s = \varepsilon_0 A_s / d_{\text{disk}}$ ($A_s = 1.5 \times 10^{-3}\ \text{m}^2$, $d_{\text{disk}} = 5.0\ \text{mm}$) and total induced current $I_{\text{ind}} = 2 N_s f_{\text{rot}} (\eta_c C_s) V_{\text{exc}} = 3.6125\ \mu\text{A}$ for $N_s = 16$ sectors at $f_{\text{rot}} = 10\ \text{Hz}$ ($\eta_c = 0.85$, $V_{\text{exc}} = 5.0\ \text{kV}$).
  * *Transient Voltage Evolution:* Evaluates $V_C(t) = V_{\text{eq}}\left(1 - e^{-t/\tau_{\text{ins}}}\right)$ where $\tau_{\text{ins}} = R_{\text{ins}} C = 100.0\ \text{s}$ ($C = 100\ \text{pF}$, $R_{\text{ins}} = 1.0\ \text{T}\Omega$) and $V_{\text{eq}} = I_{\text{ind}} R_{\text{ins}}$.
  * *Trigger & Breakdown Times:* Solves $t(V) = -\tau_{\text{ins}} \ln(1 - V / V_{\text{eq}})$ for $V_0 = 50\ \text{kV}$ ($t_0 \approx 1.3938\ \text{s}$) and $V_{\text{glass}} = 80\ \text{kV}$ ($t_{\max} \approx 2.2394\ \text{s}$).
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Computes analytical charging and leakage arrays over $[0, t_{\max}]$ and renders a publication-grade dual-y-axis figure with embedded parameter callouts.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
```bash
pip install numpy matplotlib
```

2. Run the computational script:
```bash
python wimshurst_uhv_leyden_charging.py
```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
