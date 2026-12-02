[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24681590.svg)](https://doi.org/10.5281/zenodo.24681590)

# XENONnT solar neutrino data release

XENON Collaboration, 2026

Paper: [arXiv:2608.29450](https://arxiv.org/abs/2608.29450)

This repository holds the data behind the XENONnT measurement of solar neutrinos at the
keV scale. The neutrinos scatter off electrons in the liquid xenon, and the measurement
counts how many such recoils show up in the detector. The release contains the observed
events of the two science runs SR0 and SR1b, the exposure and detection efficiency, the
energy spectrum and rate of the signal and of every background, the model of how the
detector responds to a given energy, the results quoted in the paper, and example code.

With these files you can take your own prediction for the low-energy electron-recoil
spectrum, pass it through the detector response, and compare it with the data.

**This release does not reproduce the published measurement.** The paper fits the
individual events directly, without binning them (an unbinned extended likelihood fit).
It obtains the statistical uncertainty by scanning the likelihood while refitting all
other rates (a profile likelihood scan). The systematic uncertainties were evaluated
separately, after the fit. This release gives you binned data and binned spectra
instead. If you fit them, you will land near the published best fit but not exactly on
it, and your uncertainty will not match the published one.

## Contents

| Path | Content |
|---|---|
| [`main_result/`](main_result/) | everything behind the result in the body of the paper: observed data, exposure, efficiency, detector response, and the spectrum and rate of every component |
| [`appendix/`](appendix/) | the three alternative analyses in the paper's appendices, each with its own complete rate table |
| [`results/`](results/) | the numbers quoted in the paper |
| `solarpp_response.py` | a reference implementation of the detector response, using only `numpy`, `pandas` and `scipy` |
| `plot.ipynb` | a worked example that reads every file above |

Each folder has its own `README.md` that describes the files in it.

## Conventions

Every component of the model, signal or background, comes as a **shape** plus a
**rate**.

The shape is a histogram on a uniform 0.05 keV grid. It covers the component's full
energy range, with nothing cut away at the edges of the analysis range. It is normalised
so that

```
sum(rate_evt_per_tonne_year_per_keV) * 0.05 == 1
```

The rate is listed in `rates.csv`. It sets the absolute normalisation, in events per
tonne of xenon per year, written **evt/(t·y)**, over the same full range. Every rate in
this release uses these units.

This split has one consequence worth knowing before you plot anything. Two signal models
that mostly differ in how many events they predict, such as the FEA-stepping and RRPA
models described below, have almost the same shape. The difference between them is in
the rate.

The observable is the reconstructed energy of each event, in keV. The detector sees two
light signals per event: a prompt scintillation flash (S1) and a delayed signal from the
ionisation electrons (S2). The paper reconstructs the energy from both as
`E_rec = W * (cS1/g1 + cS2/g2)`. Here cS1 and cS2 are the two signals after
position-dependent corrections, g1 and g2 are the detector gains for light and charge,
and W is the average energy needed to produce one photon or one free electron in liquid
xenon.

## Terms used

| Term | Meaning |
|---|---|
| SR0, SR1b | the two XENONnT science runs used here. They are independent datasets with different detector conditions. |
| exposure | fiducial mass times livetime, in tonne-years |
| fiducial volume, fiducial mass | the inner region of the detector kept for the analysis, and the xenon mass inside it |
| true energy, reconstructed energy | the energy actually deposited in the xenon, and the energy the detector measures for it |
| detector response | how a spectrum in true energy turns into one in reconstructed energy: energy resolution, energy bias and efficiency |
| FEA-stepping | the main signal model, based on the free electron approximation (FEA). It computes the neutrino-electron cross section as if the electrons were free, then corrects for atomic binding with a step at each electron shell |
| RRPA | the relativistic random phase approximation, a more detailed atomic calculation of the same cross section, used as an alternative signal model |
| systematic parameter | a parameter of the model other than a rate, such as the fiducial volume, the efficiency or the energy resolution. The paper evaluates their effect separately, after the fit |

## Example

```bash
uv sync                          # creates .venv from the lock file
uv run jupyter lab plot.ipynb
```

The environment is pinned for Python 3.12 in `pyproject.toml`, `uv.lock` and
`.python-version`. The notebook needs only `numpy`, `pandas`, `matplotlib` and `scipy`.
Running it from start to end takes a few minutes, almost all of it spent applying the
detector response.

## Not included

The likelihood and the code that ran the fit are not included. Neither is any way to
move the systematic parameters away from their nominal values.
`results/systematic_uncertainties.csv` tells you how large each systematic uncertainty
is, but it does not let you recompute one.

The event lists contain the reconstructed energy and nothing else. Positions, times, S1
and S2 sizes and the individual selection criteria are not released. Neither are the
calibration data behind the efficiency and the fiducial mass, nor the separate
measurements that constrain the ²¹⁴Pb, ²¹²Pb and ⁸⁵Kr rates.

The released spectra sit on a uniform 0.05 keV grid, while the fit reads each spectrum
on its own original binning. Moving to the common grid changes the predicted number of
events of any single component by less than 0.4%, and the total by less than 0.03%.

## License

The data products in this repository are licensed under the Creative Commons Attribution
4.0 International License (CC-BY-4.0).

If you use this data release, please cite both the paper and the Zenodo record below.

## References

- XENON Collaboration, *First Measurement of Solar Neutrinos through Elastic
  Neutrino-Electron Scattering at the keV Scale*,
  [arXiv:2608.29450](https://arxiv.org/abs/2608.29450) (2026). The paper is not yet
  published in a journal. This reference will be updated once it is.
- XENON Collaboration, *XENONnT solar neutrino data release*, Zenodo (2026),
  [doi:10.5281/zenodo.24681590](https://doi.org/10.5281/zenodo.24681590). This DOI
  always points to the latest version of the record.
