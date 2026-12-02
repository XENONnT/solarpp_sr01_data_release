# RRPA signal model

The main result uses the FEA-stepping model of the neutrino-electron cross section. That
model starts from the free electron approximation (FEA), which treats the atomic
electrons as free particles, then corrects for their binding with a step at each
electron shell. The relativistic random phase approximation (RRPA) is a more detailed
calculation. It includes atomic effects that FEA-stepping leaves out, such as
relativistic corrections.

| File | Content |
|---|---|
| `solarnu_rrpa.csv` | the RRPA solar neutrino spectrum, in true energy |
| `rates.csv` | the complete rate table of the fit with the RRPA model |

**Above 32 keV, the released spectrum is extrapolated, not calculated.** From the paper:

> The RRPA model predicts a cross section approximately 25% smaller than the
> FEA-stepping model, resulting in a reduced expected rate. However, the current RRPA
> calculations are evaluated up to E ≤ 32 keV, while our ROI extends to 140 keV.
> Although the RRPA model is generally expected to converge to the FEA at higher
> energies, its behavior beyond the currently calculated range has not yet been
> established. Therefore, after communicating with the authors of Ref. [RRPA], we
> approximate the [32, 140] keV region by fixing the RRPA-to-FEA ratio to its value at
> 32 keV and scaling the FEA model accordingly. The result obtained through this model
> is only an approximation and may underestimate the signal rate depending on the energy
> scale at which the RRPA model converges to the FEA.

Here, ROI (region of interest) means the analysis range.

Both shapes are normalised to 1, so the difference from FEA-stepping shows up almost
entirely in the rate. Before the fit, RRPA predicts 343 evt/(t·y), against 438 for
FEA-stepping. The best fits are 728.9 and 744.4 evt/(t·y), respectively.

The two fitted rates are close, but the fluxes are not: 12.7 against 10.2 ×
10¹⁰ cm⁻² s⁻¹. RRPA predicts fewer events for the same neutrino flux, so the same
number of observed events requires a larger flux. See `../pp_fraction/README.md` for
how a rate becomes a flux.
