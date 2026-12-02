"""Detector response of the XENONnT solar neutrino analysis, as a standalone reference.

This module turns a spectrum in true energy into the spectrum the detector would
observe in reconstructed energy, using the same model and the same nominal parameters
as the XENONnT solar neutrino likelihood fit. It depends only on ``numpy``, ``pandas``
and ``scipy``; nothing here needs the XENONnT software stack.

The response is applied in three steps, in this order:

1. :func:`smear` -- skew-Gaussian energy resolution,
2. :func:`bias` -- energy-scale bias, including the Jacobian of the shift,
3. multiplication by the detection efficiency of the science run.

Typical use::

    import pandas as pd, solarpp_response as resp

    pars = resp.load_parameters("main_result/response/parameters.csv")["sr0"]
    eff = pd.read_csv("main_result/efficiency/sr0.csv")
    tpl = pd.read_csv("main_result/templates/true_energy/pb214.csv")

    edges = resp.template_edges(tpl)
    density = tpl.rate_evt_per_tonne_year_per_keV.to_numpy()
    spectrum, counts = resp.expected_counts(
        edges, density, pars, eff, rate=4286.4, exposure=1.09245)

See ``README.md`` for the definition of the released templates and rates, and
``plot.ipynb`` for a worked comparison against the released data.
"""

from typing import Dict, Tuple

import numpy as np
import pandas as pd
from scipy.special import erf

__all__ = [
    "ROI",
    "load_parameters",
    "template_edges",
    "resolution_width",
    "skewness",
    "skew_gaussian",
    "smear",
    "smear_lines",
    "bias",
    "apply_efficiency",
    "roi_weights",
    "expected_counts",
    "expected_counts_lines",
]

#: Analysis range of the XENONnT solar neutrino fit, in keV.
ROI = (1.0, 140.0)


def load_parameters(path: str) -> Dict[str, Dict[str, float]]:
    """Read ``main_result/response/parameters.csv`` into ``{science_run: {name: value}}``."""
    table = pd.read_csv(path)
    return {
        sr: dict(zip(group.parameter, group.value))
        for sr, group in table.groupby("science_run")
    }


def template_edges(template: pd.DataFrame) -> np.ndarray:
    """Return the ``n+1`` bin edges of a released template with ``n`` rows."""
    return np.append(template.bin_left_keV.to_numpy(), template.bin_right_keV.to_numpy()[-1])


def resolution_width(energy: np.ndarray, wa: float, wb: float) -> np.ndarray:
    """Skew-Gaussian width ``w(E) = wa*sqrt(E) + wb*E`` in keV."""
    return wa * np.sqrt(energy) + wb * energy


def skewness(energy: np.ndarray, sa: float, sp: float) -> np.ndarray:
    """Dimensionless skew-Gaussian shape parameter ``alpha(E) = sa * E**(sp+1)``."""
    return sa * energy ** (sp + 1.0)


def skew_gaussian(x: np.ndarray, loc: np.ndarray, width: np.ndarray,
                  alpha: np.ndarray) -> np.ndarray:
    """Skew-Gaussian density, normalised to unit area in ``x``."""
    z = (x - loc) / width
    return np.exp(-0.5 * z ** 2) / (width * np.sqrt(2.0 * np.pi)) * (1.0 + erf(alpha * z / np.sqrt(2.0)))


def _location(energy: np.ndarray, width: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    """Shift the skew-Gaussian location so that its *mean* sits at ``energy``."""
    return energy - np.sqrt(2.0 / np.pi) * alpha * width / np.sqrt(1.0 + alpha ** 2)


def smear(edges: np.ndarray, density: np.ndarray, pars: Dict[str, float],
          n_sigma: float = 8.0) -> np.ndarray:
    """Apply the skew-Gaussian energy resolution to a true-energy spectrum.

    Args:
        edges: Bin edges of the spectrum, in keV.
        density: Spectrum in each bin, in evt/(t*y*keV).
        pars: Response parameters of one science run; uses ``sa``, ``sp``, ``wa``, ``wb``.
        n_sigma: Half-width of the smearing kernel, in units of its own width.
            The kernel is evaluated only within this band of each true energy,
            which makes the cost linear rather than quadratic in the number of
            bins; the default is far into the tails and changes nothing visible.

    Returns:
        Smeared spectrum on the same binning, same units. Bins at or below zero
        energy are dropped, exactly as the fit does.
    """
    centers = 0.5 * (edges[:-1] + edges[1:])
    widths = np.diff(edges)

    keep = np.flatnonzero(centers > 0)
    e_true, weights = centers[keep], (density * widths)[keep]

    w = resolution_width(e_true, pars["wa"], pars["wb"])
    a = skewness(e_true, pars["sa"], pars["sp"])
    loc = _location(e_true, w, a)

    out = np.zeros_like(centers)
    for start in range(0, e_true.size, 512):
        stop = min(start + 512, e_true.size)
        span = n_sigma * w[start:stop].max()

        # Output bins this chunk of true energies can reach.
        lo, hi = np.searchsorted(centers, (loc[start:stop].min() - span,
                                           loc[start:stop].max() + span))
        if hi <= lo:
            continue

        kernel = skew_gaussian(centers[lo:hi, None], loc[None, start:stop],
                               w[None, start:stop], a[None, start:stop])
        out[lo:hi] += kernel @ weights[start:stop]
    return out


def smear_lines(edges: np.ndarray, energies: np.ndarray, branching_ratios: np.ndarray,
                pars: Dict[str, float]) -> np.ndarray:
    """Build the smeared spectrum of a discrete-line source.

    Args:
        edges: Bin edges on which to evaluate the result, in keV.
        energies: True line energies, in keV.
        branching_ratios: Relative intensity of each line.
        pars: Response parameters of one science run.

    Returns:
        Spectrum in evt/(t*y*keV) per unit source rate, on the given binning.
    """
    centers = 0.5 * (edges[:-1] + edges[1:])
    w = resolution_width(energies, pars["wa"], pars["wb"])
    a = skewness(energies, pars["sa"], pars["sp"])
    loc = _location(energies, w, a)

    kernel = skew_gaussian(centers[:, None], loc[None, :], w[None, :], a[None, :])
    return kernel @ branching_ratios


def bias(edges: np.ndarray, density: np.ndarray, pars: Dict[str, float]) -> np.ndarray:
    """Apply the energy-scale bias ``(E' - E)/E = A*arctan(k*E) + B``.

    The spectrum is divided by the Jacobian ``dE'/dE`` and interpolated back onto
    the original binning, which is now read as reconstructed energy.

    Args:
        edges: Bin edges of the spectrum, in keV.
        density: Spectrum in each bin, in evt/(t*y*keV).
        pars: Response parameters of one science run; uses ``A``, ``k``, ``B``.

    Returns:
        Biased spectrum on the same binning, same units.
    """
    centers = 0.5 * (edges[:-1] + edges[1:])

    shift = pars["A"] * np.arctan(pars["k"] * centers) + pars["B"]
    slope = pars["A"] * pars["k"] / (1.0 + (pars["k"] * centers) ** 2)
    jacobian = 1.0 + shift + centers * slope

    return np.interp(centers, centers * (1.0 + shift), density / jacobian, left=0.0, right=0.0)


def apply_efficiency(edges: np.ndarray, density: np.ndarray,
                     efficiency: pd.DataFrame) -> np.ndarray:
    """Multiply a reconstructed-energy spectrum by the detection efficiency.

    Args:
        edges: Bin edges of the spectrum, in keV.
        density: Spectrum in each bin, in evt/(t*y*keV).
        efficiency: Released efficiency table, with columns ``energy_keV`` and
            ``efficiency``.

    Returns:
        Spectrum after efficiency, same binning and units. The released curve
        only covers the analysis range, so it is held constant outside it; this
        has no effect on any quantity computed inside the range.
    """
    centers = 0.5 * (edges[:-1] + edges[1:])
    return density * np.interp(centers, efficiency.energy_keV, efficiency.efficiency)


def roi_weights(edges: np.ndarray, roi: Tuple[float, float] = ROI) -> np.ndarray:
    """Width of the part of each bin that falls inside ``roi``, in keV.

    Bins straddling a boundary contribute only their overlapping fraction, which
    is how the fit treats the edges of the analysis range.
    """
    return np.clip(np.minimum(edges[1:], roi[1]) - np.maximum(edges[:-1], roi[0]), 0.0, None)


def expected_counts(edges: np.ndarray, density: np.ndarray, pars: Dict[str, float],
                    efficiency: pd.DataFrame, rate: float, exposure: float,
                    roi: Tuple[float, float] = ROI,
                    response: bool = True) -> Tuple[np.ndarray, float]:
    """Predict the observed spectrum and event count of one template source.

    Args:
        edges: Bin edges of the released template, in keV.
        density: Template, in evt/(t*y*keV), integrating to 1 over the full range.
        pars: Response parameters of the science run.
        efficiency: Released efficiency table of the science run.
        rate: Source rate multiplier, in evt/(t*y) over the full template range.
        exposure: Exposure of the science run, in tonne-years.
        roi: Analysis range, in keV.
        response: Set to ``False`` for the detector-level templates, whose
            spectra already include resolution, bias and efficiency.

    Returns:
        ``(spectrum, counts)``: the observed spectrum in evt/(t*y*keV) scaled to
        ``rate``, and the number of events expected inside ``roi``.
    """
    if response:
        smeared = smear(edges, density, pars)
        biased = bias(edges, smeared, pars)
        observed = apply_efficiency(edges, biased, efficiency)
        # The fit normalises to the spectrum after resolution and bias, so that
        # the flux smeared below zero energy is not counted as a source of events.
        norm = np.sum(biased * np.diff(edges))
    else:
        observed, norm = density, np.sum(density * np.diff(edges))

    spectrum = observed * rate / norm
    return spectrum, float(np.sum(spectrum * roi_weights(edges, roi)) * exposure)


def expected_counts_lines(edges: np.ndarray, energies: np.ndarray,
                          branching_ratios: np.ndarray, pars: Dict[str, float],
                          efficiency: pd.DataFrame, rate: float, exposure: float,
                          roi: Tuple[float, float] = ROI) -> Tuple[np.ndarray, float]:
    """Predict the observed spectrum and event count of a line source.

    The normalisation of a line source is set by the branching ratios of the
    lines that fall inside ``roi``, not by the integral of the smeared spectrum.

    Args:
        edges: Bin edges on which to evaluate the result, in keV.
        energies: True line energies, in keV.
        branching_ratios: Relative intensity of each line.
        pars: Response parameters of the science run.
        efficiency: Released efficiency table of the science run.
        rate: Source rate multiplier, in evt/(t*y) over all lines.
        exposure: Exposure of the science run, in tonne-years.
        roi: Analysis range, in keV.

    Returns:
        ``(spectrum, counts)``, as in :func:`expected_counts`.
    """
    smeared = smear_lines(edges, energies, branching_ratios, pars)
    biased = bias(edges, smeared, pars)
    observed = apply_efficiency(edges, biased, efficiency)

    weights = roi_weights(edges, roi)
    in_roi = (energies >= roi[0]) & (energies <= roi[1])
    efficiency_loss = np.sum(observed * weights) / np.sum(biased * weights)

    spectrum = observed * rate
    return spectrum, float(branching_ratios[in_roi].sum() * efficiency_loss * rate * exposure)
