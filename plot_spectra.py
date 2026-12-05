"""Plot the recorded emission spectra and list their strongest peaks."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

SOURCES = {
    "CFL": "CFL.csv",
    "Household LED": "HOUSEHOLD_LED.csv",
    "Mobile flashlight": "MOBILE_FLASH_LIGHT.csv",
    "Green LED": "GREEN_LED.csv",
    "Green laser": "GREEN_LASER.csv",
    "Incandescent lamp": "INCANDESCENT_LAMP.csv",
}


def load(path):
    """Return wavelength (nm) and intensity (a.u.), skipping the file header."""
    rows = []
    with open(path, errors="replace") as f:
        for line in f:
            parts = line.strip().split(",")
            try:
                rows.append((float(parts[0]), float(parts[1])))
            except (ValueError, IndexError):
                continue
    return np.array(rows).T


def fwhm(x, y):
    """Full width at half maximum of the strongest peak, above the minimum."""
    i = y.argmax()
    half = (y[i] + y.min()) / 2
    left = right = i
    while left > 0 and y[left] > half:
        left -= 1
    while right < len(y) - 1 and y[right] > half:
        right += 1
    x_left = np.interp(half, [y[left], y[left + 1]], [x[left], x[left + 1]])
    x_right = np.interp(half, [y[right], y[right - 1]], [x[right], x[right - 1]])
    return x_right - x_left


fig, axes = plt.subplots(3, 2, figsize=(10, 10), sharex=True)
print(f"{'Source':18} {'Peak (nm)':>9} {'E (eV)':>7} {'FWHM (nm)':>10}")

for ax, (name, filename) in zip(axes.flat, SOURCES.items()):
    x, y = load(Path("data") / filename)
    peak = x[y.argmax()]
    # The incandescent spectrum has overlapping humps, so no width is quoted
    width = "-" if name == "Incandescent lamp" else f"{fwhm(x, y):.1f}"
    print(f"{name:18} {peak:9.1f} {1240 / peak:7.2f} {width:>10}")

    ax.plot(x, y, color="#2a78d6", linewidth=1)
    ax.set_title(f"{name} (strongest peak {peak:.1f} nm)", fontsize=10)
    ax.grid(color="#e6e5e0", linewidth=0.8)

fig.supxlabel("Wavelength (nm)")
fig.supylabel("Intensity (a.u.)")
fig.tight_layout()
Path("figures").mkdir(exist_ok=True)
fig.savefig("figures/spectra.png", dpi=160)
plt.show()
