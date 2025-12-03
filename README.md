[![License: CC-BY-4.0](https://img.shields.io/badge/License-CC--BY--4.0-blue.svg)]
[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)]


# decadal-prediction-diagnostics

**Purpose:** Example, well-documented repository tailored to demonstrate decadal climate prediction diagnostics,
ensemble post-processing, and reproducible Python workflows — suitable for inclusion in a BSC application.

This repository includes:
- modular Python scripts for loading and processing NetCDF-like datasets (`netcdf_loader.py`, `metrics.py`, `postprocessing.py`)
- an example Jupyter notebook (`notebooks/01_decadal_diagnostics.ipynb`) that generates synthetic hindcast data,
  computes ACC, RPC and RPS-like diagnostics, performs a simple NAO-like ensemble subsetting, and produces publication-style plots.
- `environment.yml` with an example conda environment
- `README` with usage instructions

**Structure**
```
decadal-prediction-diagnostics/
├─ environment.yml
├─ README.md
├─ notebooks/
│  └─ 01_decadal_diagnostics.ipynb
├─ scripts/
│  ├─ netcdf_loader.py
│  ├─ metrics.py
│  └─ postprocessing.py
└─ examples/
   └─ synthetic_data_generation.py
```

## Quick start

1. Create conda environment:
```bash
conda env create -f environment.yml
conda activate decadal-pred
```

2. Run the notebook:
```bash
jupyter notebook notebooks/01_decadal_diagnostics.ipynb
```

The notebook uses synthetic data so it runs without external data downloads. Replace the synthetic data section with real NetCDF reading (ESGF/ESGF-L download or local files) when you're ready.

## Notes for BSC reviewers
- Code uses `xarray` and `dask` friendly patterns to scale to larger NetCDF ensembles.
- Scripts are modular and documented — meant to be extended to real CESM/CMIP datasets.
- The repository includes a short example of ensemble subsetting (NAO-style matching) and ACC computation.

