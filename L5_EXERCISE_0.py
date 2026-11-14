import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Discrete Inverter VTC (VDD = 5.0 V)
df_disc = pd.read_csv('POUT.txt', sep=r'\s+')
vin_disc = df_disc.iloc[:, 0].values / 5.0
vout_disc = df_disc.iloc[:, 1].values / 5.0

# 2. Load 65 nm CMOS Inverter VTC (update filename and VDD_65nm if 1.0 V or 1.2 V)
vdd_65nm = 1.0
df_65 = pd.read_csv('s7_vtc.txt', sep=r'\s+')
vin_65 = df_65.iloc[:, 0].values / vdd_65nm
vout_65 = df_65.iloc[:, 1].values / vdd_65nm

# 3. Calculate normalized switching thresholds (Vm / VDD at VOUT / VDD = 0.5)
vm_norm_disc = np.interp(0.5, vout_disc[::-1], vin_disc[::-1])
vm_norm_65 = np.interp(0.5, vout_65[::-1], vin_65[::-1])

# 4. Plot Overlaid Normalized VTCs
plt.figure(figsize=(8, 5))
plt.plot(vin_65, vout_65, label=f'65 nm CMOS Inverter ($V_m/V_{{DD}} = {vm_norm_65:.2f}$)', color='#2ca02c', linewidth=2.2)
plt.plot(vin_disc, vout_disc, label=f'Discrete Inverter 2N7000/BS250P ($V_m/V_{{DD}} = {vm_norm_disc:.2f}$)', color='#1f77b4', linewidth=2.2, linestyle='--')

# Reference lines at VOUT/VDD = 0.5 and ideal unity-gain line
plt.axhline(0.5, color='gray', linestyle=':', linewidth=1)
plt.plot(vm_norm_65, 0.5, 'go', markersize=6)
plt.plot(vm_norm_disc, 0.5, 'bo', markersize=6)

plt.title('Normalized VTC Comparison: 65 nm CMOS vs. Discrete Inverter', fontsize=12, fontweight='bold')
plt.xlabel('Normalized Input Voltage ($V_{IN} / V_{DD}$)', fontsize=11)
plt.ylabel('Normalized Output Voltage ($V_{OUT} / V_{DD}$)', fontsize=11)
plt.xlim(0, 1)
plt.ylim(-0.05, 1.05)
plt.grid(True, linestyle=':', alpha=0.8)
plt.legend(loc='upper right', frameon=True)
plt.tight_layout()

plt.savefig('vtc_comparison_65nm_300dpi.png', dpi=300)
plt.show()