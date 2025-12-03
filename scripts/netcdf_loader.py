
"""netcdf_loader.py

Utility functions for loading NetCDF-like datasets. In this example repository,
functions generate or load synthetic data so notebooks can run offline.
Replace `generate_synthetic_hindcast` with real NetCDF loading using xarray.open_dataset.
"""
import numpy as np
import xarray as xr

def generate_synthetic_hindcast(n_members=40, n_years=60, lat=10, lon=20, seed=0):
    """Create a synthetic ensemble of decadal hindcasts:
    dimensions: member x time x lat x lon
    - n_years represents number of start years (e.g., 1960-2019)
    - each 'hindcast' is a multi-year-average value per start; here simplified to single time per start
    """ 
    rng = np.random.default_rng(seed)
    # Create spatial grid
    lats = np.linspace(-10, 30, lat)
    lons = np.linspace(-30, 60, lon)
    # Synthetic observed signal (low-frequency)
    time = np.arange(n_years)
    obs_trend = 0.01 * (time - n_years/2)  # weak linear trend
    # large-scale mode (e.g., NAO-like) varying slowly
    low_freq = 0.5 * np.sin(2 * np.pi * time / 20.0)
    obs = np.zeros((n_years, lat, lon))
    for t in range(n_years):
        obs[t] = obs_trend[t] + low_freq[t] * np.outer(np.cos(np.deg2rad(lats)), np.ones(lon))
    # Ensemble forecasts: add member noise and some predictable component
    ens = rng.normal(scale=0.7, size=(n_members, n_years, lat, lon))
    # add a fraction of the predictable low_freq to ensemble means
    for m in range(n_members):
        ens[m] += 0.6 * low_freq[np.newaxis, :, np.newaxis, np.newaxis]
    # construct xarray Dataset
    ds = xr.Dataset(
        {
            'forecast': (('member','time','lat','lon'), ens),
            'observation': (('time','lat','lon'), obs)
        },
        coords={
            'member': np.arange(n_members),
            'time': np.arange(n_years),
            'lat': lats,
            'lon': lons
        }
    )
    return ds

def load_netcdf_placeholder(path):
    """Placeholder function to load a NetCDF using xarray. Left as example."""
    return xr.open_dataset(path)
