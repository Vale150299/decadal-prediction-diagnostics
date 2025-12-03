
"""Generate synthetic decadal hindcast dataset (for demo/testing).

Run this module to save a small NetCDF file under examples/ for testing.
"""
import xarray as xr
from scripts.netcdf_loader import generate_synthetic_hindcast

def main():
    ds = generate_synthetic_hindcast(n_members=40, n_years=60, lat=12, lon=24, seed=42)
    ds.to_netcdf('examples/synthetic_hindcast.nc')
    print('Saved examples/synthetic_hindcast.nc')

if __name__ == '__main__':
    main()
