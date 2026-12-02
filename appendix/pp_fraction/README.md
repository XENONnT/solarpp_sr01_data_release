# pp and non-pp parts of the solar neutrino spectrum

The Sun produces neutrinos in several nuclear reactions. Most of them come from the
proton-proton (*pp*) reaction, which is what the paper reports a flux for. Inside the
analysis range, *pp* neutrinos make up 89.0% of the expected signal. Most of the
remainder comes from ⁷Be neutrinos. Less than 1% comes from ⁸B, ¹³N, ¹⁵O, ¹⁷F, *hep*
and *pep* neutrinos combined. These fractions come from the B16-GS98 standard solar
model.

The fit cannot tell the two parts apart, so it scales the whole solar neutrino spectrum
with a single rate. The paper then assumes that the two parts keep the ratio predicted
by the solar model, and converts the fitted rate into a *pp* flux as

```
pp flux = 5.98e10 / (cm² s) × bestfit / nominal
```

where 5.98 × 10¹⁰ cm⁻² s⁻¹ is the *pp* flux predicted by the solar model, and `bestfit`
and `nominal` are the solar neutrino rates in the `rates.csv` of the fit in question.
For the main result, this gives 5.98 × 744.4 / 438.3 = 10.2 × 10¹⁰ cm⁻² s⁻¹.

The spectra in this folder let you redo that split, or use the two parts separately,
for either signal model.

| File | Content |
|---|---|
| `solarnu_stepping_pp.csv`, `solarnu_stepping_non_pp.csv` | the FEA-stepping spectrum, split into its two parts |
| `solarnu_rrpa_pp.csv`, `solarnu_rrpa_non_pp.csv` | the RRPA spectrum, split into its two parts |
| `rates.csv` | the expected rate of each part |

The paper never fits the two parts separately, so `rates.csv` has no best-fit column.
Its `constraint` columns show how the two parts would enter such a fit: the *pp* rate
free, and the non-*pp* rate held to its solar model prediction within ±2.62%.

The two parts were computed separately from the total spectrum. As a result, their rates
add up to slightly different totals: 0.13% below the total for FEA-stepping, and 0.24%
above it for RRPA.
