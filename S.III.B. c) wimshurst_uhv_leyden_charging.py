import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# UHV ELECTROSTATIC CHARGING OF LEYDEN JARS (0 to 80 kV Physical Limit)
# =============================================================================
eps0 = 8.8541878128e-12
V0 = 50000.0            # Nominal gap trigger threshold (50 kV)
V_glass = 80000.0       # Borosilicate glass breakdown ceiling (80 kV)

R = 10.0                # Loop resistance (10 Ohms)
C = 100.0e-12           # Leyden jar capacitance (100 pF)
R_ins = 1.0e12          # Alumina standoff insulation resistance (1 TOhm)

Ns = 16
f_rot = 10.0
A_s = 1.5e-3
d_disk = 5.0e-3
eta_c = 0.85
V_exc = 5000.0

C_s = eps0 * A_s / d_disk
I_ind = 2.0 * Ns * f_rot * (eta_c * C_s) * V_exc   # 3.6125 uA
tau_ins = R_ins * C                                # 100.0 s
V_eq = I_ind * R_ins                               # Internal integration constant

t0 = -tau_ins * np.log(1.0 - V0 / V_eq)            # 1.3938 s (50 kV)
t_max = -tau_ins * np.log(1.0 - V_glass / V_eq)    # 2.2394 s (80 kV)

Q0 = C * V0
U0 = 0.5 * C * V0**2
I_leak_50 = V0 / R_ins                             # 50.0 nA

# Curve plotted strictly up to the 80 kV physical breakdown of the Leyden jars
t = np.linspace(0, t_max, 1000)
V_C = V_eq * (1.0 - np.exp(-t / tau_ins))
I_leak = V_C / R_ins

# =============================================================================
# GRAPHICAL RENDERING
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax1 = plt.subplots(figsize=(8.4, 5.3), dpi=100)

# Destructive ceiling above 80 kV (where the straight line physically ends)
ax1.axhspan(V_glass / 1e3, 98, color='#e63946', alpha=0.12,
            label='Borosilicate Glass Dielectric Breakdown (> 80 kV)')
ax1.axhline(V_glass / 1e3, color='#d62828', linestyle=':', lw=1.5,
            label='Leyden Jar Dielectric Limit (80.0 kV)')

# Nominal operating threshold at 50 kV
ax1.axhline(V0 / 1e3, color='#2a9d8f', linestyle='--', lw=1.3,
            label='Nominal Gap Trigger Threshold ($V_0 = 50.0$ kV)')

# Charging ramp V_C(t) ending at 80 kV
color_v = '#003366'
ax1.plot(t, V_C / 1e3, color=color_v, lw=2.4,
         label='Leyden Jar Charging Ramp $V_C(t)$ ($I_{\\mathrm{corona}} = 0$)')

# Key physical points on the ramp
ax1.scatter([t0], [V0 / 1e3], color='#2a9d8f', edgecolors='black', zorder=6, s=55)
ax1.scatter([t_max], [V_glass / 1e3], color='#d62828', marker='X', edgecolors='black', zorder=6, s=65)

ax1.set_title('UHV Electrostatic Charging of 100 pF Leyden Jars ($P = 10^{-9}$ mbar)\n'
              'Nominal Operation (50 kV) vs. Dielectric Breakdown Ceiling (80 kV)',
              fontsize=10.5, fontweight='bold', pad=10)
ax1.set_xlabel('Charging Time $t$ (s)', fontsize=10)
ax1.set_ylabel('Capacitor Voltage $V_C$ (kV)', color=color_v, fontsize=10)
ax1.tick_params(axis='y', labelcolor=color_v)
ax1.set_xlim(0, 2.55)
ax1.set_ylim(0, 95)
ax1.grid(True, linestyle=':', alpha=0.65)

# Secondary axis: Alumina standoff leakage current (nA)
ax2 = ax1.twinx()
color_i = '#8B4513'
ax2.plot(t, I_leak * 1e9, color=color_i, lw=1.7, linestyle='-.',
         label='Alumina Standoff Leakage $I_{\\mathrm{leak}}(t) = V_C / R_{\\mathrm{ins}}$')
ax2.set_ylabel('Standoff Leakage Current $I_{\\mathrm{leak}}$ (nA)', color=color_i, fontsize=10)
ax2.tick_params(axis='y', labelcolor=color_i)
ax2.set_ylim(0, 95)

# Annotation 1: Nominal Operating Trigger (50 kV)
ax1.annotate(f'Nominal Gap Trigger ($t_0 = {t0:.2f}$ s)\n'
             f'$V_0 = 50.0$ kV, $Q_0 = 5.0\\ \\mu$C, $U_0 = 125.0$ mJ\n'
             f'$I_{{\\mathrm{{leak}}}} = 50.0$ nA (Safety Margin: 30 kV)',
             xy=(t0, 50.0), xytext=(0.18, 63.0),
             arrowprops=dict(arrowstyle='->', color='#2a9d8f', lw=1.3),
             fontsize=8.2, fontweight='bold', color='#1b4332',
             bbox=dict(boxstyle='round,pad=0.35', fc='#f1faee', ec='#2a9d8f', lw=0.9))

# Annotation 2: Physical End of the Ramp (80 kV Glass Breakdown)
ax1.annotate(f'Physical End of Ramp ($t = {t_max:.2f}$ s)\n'
             f'Glass Puncture at $80.0$ kV ($U = 320.0$ mJ)',
             xy=(t_max, 80.0), xytext=(1.35, 85.5),
             arrowprops=dict(arrowstyle='->', color='#d62828', lw=1.3),
             fontsize=8.2, fontweight='bold', color='#800000',
             bbox=dict(boxstyle='round,pad=0.35', fc='#fff5f5', ec='#d62828', lw=0.9))

# Clean parameters box (NO 3.61 MV reference)
specs_text = (f'UHV Charging Parameters:\n'
              f'$I_{{\\mathrm{{ind}}}} = {I_ind*1e6:.4f}\\ \\mu$A ($N_s={Ns}$, $f_{{\\mathrm{{rot}}}}={f_rot:.0f}$ Hz)\n'
              f'$C = 100.0$ pF, $R_{{\\mathrm{{ins}}}} = 1.0\\ \\mathrm{{T}}\\Omega$\n'
              f'Linear Ramp Rate: $36.13$ kV/s')
ax1.text(0.04, 0.50, specs_text, transform=ax1.transAxes, fontsize=8.0,
         verticalalignment='top', color='#1A1A1A',
         bbox=dict(boxstyle='round,pad=0.35', fc='#F4F7FA', ec='#7A99B8', lw=0.8))

l1, lb1 = ax1.get_legend_handles_labels()
l2, lb2 = ax2.get_legend_handles_labels()
ax1.legend(l1 + l2, lb1 + lb2, loc='lower right', fontsize=7.6, framealpha=0.95)

plt.tight_layout()
plt.show()
