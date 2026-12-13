# Spectral Analysis of Light Sources

Emission spectra of six light sources, recorded with a portable fibre optic spectrometer and analysed to compare how each source produces light. The spectra were plotted in Origin for the report, and also with Python (matplotlib) in this repository.

![Emission spectra of the six sources](figures/spectra.png)

## Light sources

Compact fluorescent lamp (CFL), household LED, mobile flashlight, green LED, green laser and incandescent lamp.

## Experimental setup

![Schematic model of the experimental setup](report/experimental_setup.png)

*Schematic model made in Blender (not to scale).*

Light from each source is carried by an optical fibre to the spectrometer, which is connected to a computer running SpectraLab.

| Setting | Value |
|---|---|
| Exposure time | 400 ms |
| Gain | 2 |
| Capture mode | Single shot |
| Wavelength range | 400 to 899.5 nm |
| Step | 0.5 nm |
| Intensity | Arbitrary units |

## Results

| Source | Strongest peak (nm) | Other peaks (nm) | Photon energy (eV) | FWHM (nm) |
|---|---|---|---|---|
| CFL | 543.5 | 432.5, 574.0, 608.0 | 2.28 | 2.6 |
| Household LED | 574.0 | 453.5 | 2.16 | 142 |
| Mobile flashlight | 595.0 | 451.5 | 2.08 | 132 |
| Green LED | 570.5 | none | 2.17 | 14.7 |
| Green laser | 530.0 | 801.5 | 2.34 | 1.7 |
| Incandescent lamp | 687.5 | 771.5, 821.5 | 1.80 | not quoted |

The values are those in the report. `plot_spectra.py` measures the FWHM above the minimum of each spectrum, so its widths differ slightly from the report (for example 140.9 nm instead of 142 nm for the household LED, and 14.1 nm instead of 14.7 nm for the green LED). The peak positions and photon energies are identical.

- **CFL:** sharp lines over a continuum, consistent with mercury and rare-earth phosphor emission.
- **White LEDs:** a blue peak from the LED chip and a broad band from the phosphor.
- **Green LED:** a single band.
- **Green laser:** a narrow line, with a weaker infrared peak consistent with leaked pump light from a DPSS laser.
- **Incandescent lamp:** broad emission with humps and dips whose cause this measurement cannot identify.

**Limitations:** the wavelength calibration was not checked against a reference lamp, and intensity was not calibrated. Peak heights should not be used to compare brightness between sources.

**Laser safety:** the infrared peak is nearly invisible to the eye.

## Plotting

- **Origin:** all six spectra were plotted in Origin for the report. The graphs are in [`report/origin_graphs/`](report/origin_graphs/) and are used in [`report/report.pdf`](report/report.pdf).
- **Python:** `plot_spectra.py` and `plot_spectra.ipynb` redraw the same spectra with matplotlib and list the strongest peaks. This is the figure at the top of this page.

## Repository structure

| Path | Contents |
|---|---|
| `data/` | Spectrometer CSV files |
| `plot_spectra.py` | Plots the spectra and lists the strongest peaks |
| `plot_spectra.ipynb` | The same analysis as a notebook |
| `figures/` | Plot produced by the script |
| `report/` | Report (PDF), the setup schematic, and the graphs made in Origin (`origin_graphs/`) |
| `setup/` | Blender model of the setup |

## Usage

```bash
pip install -r requirements.txt
python plot_spectra.py
```

Run it from the repository folder. The Python plots are an addition to the Origin graphs in the report.

## Author

**Shaun Shoby**
MSc Physics, CUSAT
