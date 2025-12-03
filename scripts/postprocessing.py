
"""postprocessing.py

Ensemble post-processing utilities: simple NAO-like matching and ensemble subsetting.
"""
import numpy as np
import xarray as xr

def compute_nao_index(field):
    """Compute a toy NAO-like index by averaging over latitude and longitude.
    field: DataArray(time, lat, lon)
    returns: 1D DataArray (time,)
    """
    return field.mean(dim=('lat','lon')).squeeze()

def subset_by_index_match(ds, n_select=20):
    """Select ensemble members whose index is closest to ensemble-mean adjusted index.
    ds: Dataset with variable 'forecast' (member,time,lat,lon)
    Returns subset Dataset with selected members.
    """
    ens = ds['forecast']  # member,time,lat,lon
    # compute member indices as spatial mean over region and time-mean
    member_index = ens.mean(dim=('lat','lon','time')).values  # shape member
    mean_index = member_index.mean()
    # find members closest to mean_index
    order = np.argsort(np.abs(member_index - mean_index))
    selected = order[:n_select]
    subset = ds.sel(member=selected)
    return subset
