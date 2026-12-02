# Carbon-14

**¹⁴C is a hypothesis that the experiment cannot test, not a measured background.**
XENONnT has no indication that any ¹⁴C is present in the detector.

The hypothesis is that ¹⁴C is carried by carbon dioxide (CO₂) left over in the xenon.
The fit allows up to 100 ppt (parts per trillion) of CO₂. This figure is not a
measurement. It is the detection limit for residual CO₂ that the manufacturer of the gas
purifier quotes, so it is an upper bound on how much CO₂ could have gone unnoticed. A
gas analysis of the detector, done before it was filled with xenon, found a negligible
CO₂ level. XENONnT also runs a second, separate purification system for the liquid
xenon, which this bound does not take into account.

The paper studies ¹⁴C anyway, and this release includes it, because the ¹⁴C beta
spectrum looks very much like the solar neutrino signal. The question is how much of
the signal such a background could absorb. Under this conservative assumption, the
significance of the measurement drops from 5.0σ to 4.3σ.

| File | Content |
|---|---|
| `c14.csv` | the ¹⁴C beta spectrum in true energy, ending at 156 keV |
| `rates.csv` | the complete rate table of the fit that includes ¹⁴C |

The ¹⁴C rate is in evt/(t·y), like every other rate. The analysis converts
1 ppt of CO₂ into 0.653 evt/(t·y), so the 100 ppt bound corresponds to 65.3 evt/(t·y).
The fit lets the ¹⁴C rate take any value between 0 and 65.3 evt/(t·y), and the best fit
ends up at the upper end. The `nominal` value of 32.65 evt/(t·y) in `rates.csv` is just
the middle of that interval; it plays no role in the fit.
