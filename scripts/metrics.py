
"""metrics.py

Common verification metrics used for decadal prediction diagnostics.
Includes ACC, RPC, and RPS implementations that accept numpy/xarray inputs.
"""
import numpy as np
import xarray as xr

def anomaly_correlation_coefficient(forecast, observation, dim='time'):
    """Compute ACC between forecast and observation along dimension dim.
    forecast: array-like (time, lat, lon) or (time, ...) depending on input
    observation: array-like (time, ...)
    Returns ACC as xarray DataArray with remaining spatial dims.
    """
    f = xr.DataArray(forecast)
    o = xr.DataArray(observation)
    f_mean = f.mean(dim=dim)
    o_mean = o.mean(dim=dim)
    num = ((f - f_mean) * (o - o_mean)).sum(dim=dim)
    den = np.sqrt(((f - f_mean)**2).sum(dim=dim) * ((o - o_mean)**2).sum(dim=dim))
    acc = num / den
    return acc

def ratio_of_predictable_components(ACC, sigma_f_sig, sigma_f_tot, sigma_o_tot):
    """Compute a simplified RPC diagnostic for demonstration purposes.
    This function is illustrative only and should be adapted for operational use.
    """
    return (ACC * (sigma_o_tot / (sigma_f_sig + 1e-8))).mean().item()
