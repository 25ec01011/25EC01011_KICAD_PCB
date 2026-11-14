import pandas as pd
import matplotlib.pyplot as plt

# Load the exported file (auto-detects tab or comma)
df = pd.read_csv("Vout.csv", sep=None, engine="python")
print(df.columns)                 # check the column names

vin = df.iloc[:, 0].astype(float)
vout = df.iloc[:, 1].astype(float)

vm = 2.23                         # switching threshold from LTspice
vdd = 5.0

plt.figure(figsize=(6, 4))
plt.plot(vin, vout, label="V(out)")
plt.axvline(vm, linestyle="--", color="gray")
plt.axhline(vdd / 2, linestyle=":", color="gray")
plt.plot(vm, vdd / 2, "ro", label=f"Vm = {vm:.2f} V")
plt.xlabel("VIN (V)")
plt.ylabel("VOUT (V)")
plt.title("Voltage transfer curve, discrete CMOS inverter")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("vtc.png", dpi=300)
plt.show()