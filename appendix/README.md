# Appendix

The three alternatives to the main result that the paper reports in its appendices.

Each folder has its own complete `rates.csv`, with the same columns as
`../main_result/rates.csv`, so you can work from a single folder. Where a spectrum is
the same as in the main result, the rate table simply points to the file in
`../main_result/`.

| Folder | What changes | Published solar *pp* flux | Significance |
|---|---|---|---|
| `rrpa/` | the RRPA signal model replaces FEA-stepping | 12.7 ± 2.5 | 5.0σ |
| `carbon14/` | a hypothetical ¹⁴C background is added | 8.7 +2.8/−2.1 | 4.3σ |
| `pp_fraction/` | the solar neutrino spectrum is split into its *pp* and non-*pp* parts | no separate fit | |

For comparison, the main result is 10.2 ± 2.0 at 5.0σ. Fluxes are in units of
10¹⁰ cm⁻² s⁻¹, and the significance is measured against the hypothesis that there is no
solar neutrino signal. The full numbers are in `../results/`.
