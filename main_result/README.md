# Main result

Everything behind the result in the body of the paper: the FEA-stepping model of the
solar neutrino signal, all backgrounds, and no ¹⁴C component.

| Path | Content |
|---|---|
| `data/` | the observed events |
| `exposure.csv` | livetime, fiducial mass and exposure per science run |
| `efficiency/` | total detection efficiency versus reconstructed energy |
| `rates.csv` | the expected, constrained and best-fit rate of every component |
| `response/parameters.csv` | the parameters of the energy resolution and the energy bias |
| `templates/` | the shape of every component |

## `data/`

One row per event, in a single column `energy_keV`.

| File | Events | Energy range | Livetime [d] | Fiducial mass [t] | Exposure [t·y] |
|---|---:|---|---:|---:|---:|
| `sr0.csv`  |  3758 | 1 – 140 keV |  96.521 | 4.1340 | 1.0925 |
| `sr1b.csv` | 21086 | 1 – 140 keV | 117.838 | 4.2372 | 1.3670 |

These are exactly the events the measurement used. They pass every analysis selection of
their science run. In particular, each event lies inside the fiducial volume, has a
valid S1 and S2 signal, is not tagged by the muon veto, and has a reconstructed energy
between 1 and 140 keV. Nothing has been subtracted from the lists. They contain no
hidden (blinded) region and no artificially injected (salted) events.

SR0 and SR1b are independent datasets. Their exposure, efficiency and backgrounds all
differ, so a fit treats each one as a separate term in the likelihood. Do not merge the
two event lists.

## `efficiency/`

Columns `energy_keV`, `efficiency`, `efficiency_unc_lower`, `efficiency_unc_upper`, on a
0.05 keV grid from 1 to 140 keV. This is the total detection efficiency: the probability
that an event at a given reconstructed energy is detected, reconstructed and kept by the
selection. It rises steeply from about 10% at 1 keV, and levels off between 80% and 88%
above about 3 keV.

`efficiency_unc_lower` and `efficiency_unc_upper` are the 1σ distances below and above
`efficiency`, not the edges of the band. The uncertainty is fully correlated across
energy: the whole curve moves up or down together, and the bins do not vary
independently of each other.

The efficiency does not include the energy resolution or the energy bias. Those are
applied in separate steps, described under `response/parameters.csv` below.

## `rates.csv`

One row per component and science run. Every rate is in evt/(t·y) and covers the
component's full energy range.

| Column | Meaning |
|---|---|
| `component` | the component this row describes |
| `science_run` | `sr0`, `sr1b`, or `sr0+sr1b` for a rate that is a single parameter shared by both runs |
| `template` | path to the shape, relative to the top of the repository |
| `spectrum_format` | `histogram`, or `lines` for a component made of discrete energy lines |
| `detector_response` | `not_included` or `already_included`, explained under `templates/` |
| `nominal_evt_per_tonne_year` | the expected rate before the fit |
| `constraint` | how that expectation enters the fit: `gaussian` (a Gaussian penalty around it), `free` (no constraint), or an allowed interval |
| `constraint_sigma_evt_per_tonne_year` | the 1σ width of the Gaussian penalty, where there is one |
| `bestfit_evt_per_tonne_year` | the published best fit |

The solar neutrino, ¹³⁶Xe and ¹²⁴Xe rates are each shared between the two science runs.
Every other rate is fitted separately for each run.

## `templates/`

Each shape is normalised to 1 evt/(t·y) over its full range, on a uniform 0.05 keV grid.
The columns are `bin_left_keV`, `bin_right_keV` and `rate_evt_per_tonne_year_per_keV`.
The folder a shape sits in tells you what to do with it.

| Folder | Components | What to do with it |
|---|---|---|
| `true_energy/` | solar neutrinos, ¹³⁶Xe (two shapes), ¹³³Xe, ²¹⁴Pb, ²¹²Pb, ⁸⁵Kr, and a tritium-like (³H-like) component | spectra in true energy. Apply the resolution, bias and efficiency yourself |
| `with_response/` | radioactivity of the detector materials, and accidental coincidences (unrelated S1 and S2 signals paired by chance), per science run | derived in reconstructed energy, so the detector response is **already included**. Apply nothing |
| `lines/` | ¹²⁴Xe, ¹²⁵I, ⁸³ᵐKr | discrete lines, given as `energy_keV` and `branching_ratio` instead of a histogram |

For a line component, the rate multiplies the branching ratios directly. All lines lie
inside the analysis range, and their branching ratios sum to 0.999 for ¹²⁴Xe and 0.992
for ¹²⁵I, not exactly 1. ¹²⁴Xe decays by capturing two
atomic electrons at once, and each line corresponds to one pair of electron shells. The
capture of both electrons from the innermost (K) shell carries 72.4% by itself. The 20
weakest of the 50 lines together carry less than 0.01%; they are included for
completeness only.

The shape of the ¹³⁶Xe double beta decay spectrum depends on a nuclear model that is not
settled. It comes as two shapes, one for each of the two candidate models: Higher-State
Dominance (HSD) and Single-State Dominance (SSD). The fit uses an equal mix of the two,
and the difference between them is one of the quoted systematic uncertainties. In
`rates.csv`, both paths share one `template` field, separated by `;`.

**Nothing is defined above 200 keV.** The materials spectrum stops at 200 keV, the
accidental coincidences stop at 10 keV, and the selection efficiency was derived from a
fit over 0 to 200 keV. Several true-energy spectra nevertheless extend beyond 200 keV,
up to 2.46 MeV for ¹³⁶Xe. This is because each rate covers its component's full range,
and you need that full range to turn a rate into a number of events. Use the high-energy
tail for normalisation only.

## `response/parameters.csv`

The detector response turns a true-energy spectrum into a reconstructed-energy spectrum
in three steps.

1. **Resolution.** The spectrum is smeared with a skew-Gaussian: a Gaussian with an
   asymmetric tail. Its mean sits at the true energy `E`. `w` below is its scale
   parameter, which equals the standard deviation only when the asymmetry is zero.
2. **Bias.** The energy scale is shifted slightly. The spectrum is rescaled at the same
   time, so that the number of events does not change.
3. **Efficiency.** The result is multiplied by the efficiency curve of the science run.

```
w(E)         = wa * sqrt(E) + wb * E      width of the resolution, keV
alpha(E)     = sa * E**(sp + 1)           asymmetry of the resolution, dimensionless
(E' - E) / E = A * arctan(k * E) + B      relative energy bias
```

| | A | k | B | sa | sp | wa | wb |
|---|---:|---:|---:|---:|---:|---:|---:|
| SR0  | 0.01977 | 0.01707 |  0.0     | 1.999 | −1.256 | 0.372 | 0.00436  |
| SR1b | 0.01730 | 0.01900 | −0.0158  | 3.610 | −1.382 | 0.428 | 0.001782 |

The paper varies all seven parameters within their uncertainties to evaluate the
systematic uncertainty. Here they are fixed at the values above.
`../solarpp_response.py` implements the three steps, as well as the normalisation that
turns a rate into a number of events.
