# Results

The numbers quoted in the [paper](https://arxiv.org/abs/2608.29450).

| File | Content |
|---|---|
| `solar_neutrino_result.csv` | the measured solar neutrino rate and solar *pp* flux, for each of the three fits |
| `systematic_uncertainties.csv` | the breakdown of the uncertainty on the best-fit number of solar neutrino events |
| `xe124_dec_half_life.csv` | the ¹²⁴Xe half-life measured in the same fit |

## `solar_neutrino_result.csv`

One row per fit. The `variant` column matches the folder that holds its rates:
`main_result`, `rrpa` or `carbon14`. The next three columns name the section of the
paper, the signal model and how ¹⁴C was treated.

Each row then gives:

- the fitted solar neutrino rate in evt/(t·y), with its statistical, systematic and
  total uncertainty, each as an upper and a lower value;
- the solar *pp* flux in units of 10¹⁰ cm⁻² s⁻¹, with its total uncertainty. How the
  rate is converted into a flux is explained in `../appendix/pp_fraction/README.md`;
- the significance, measured against the hypothesis that there is no solar neutrino
  signal;
- the difference from the *pp* flux measured by the Borexino experiment, in standard
  deviations;
- the goodness-of-fit p-value, from a Pearson χ² test.

An empty cell means the paper does not quote that number for that fit.

## `systematic_uncertainties.csv`

Each row is one source of uncertainty on the best-fit number of solar neutrino events,
in percent.

The first seven rows are the systematic parameters: parameters of the model other than
the rates, labelled "non-rate systematic parameter". The paper evaluates each one
separately, after the fit.

The last three rows give the seven sources added in quadrature, the uncertainty from the
profile likelihood (statistics plus the uncertainty of the fitted rates), and the total
of the two.

These numbers tell you how large each systematic uncertainty is. They do not let you
recompute one, because the parameters behind them are fixed at their nominal values
everywhere in this release.

## `xe124_dec_half_life.csv`

¹²⁴Xe decays by capturing two atomic electrons at once (double electron capture). The
same fit measures its half-life. The paper uses it as an independent check that the fit
works, and compares it with the weighted average of the measurements by XENON1T, LZ and
PandaX.
