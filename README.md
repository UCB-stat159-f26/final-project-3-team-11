# Temporal Patterns of Police Activity in Berkeley
[![Open in Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-3-team-11/main)

In this project, we investigated whether calls for service and recorded police activity in Berkeley followed similar patterns across hours of the day and days of the week. We compared Berkeley Police Department calls for service with police stops in 2024–2025 and with arrests from November 1–24, 2026. We used visualizations and comparisons of hourly distributions to see when each type of activity was most common, and we calculated correlations between daily counts to see whether activity levels tended to rise and fall together. The Arrests Log captures recorded arrests and therefore reflects only a subset of crime incidents.

## Data

The source datasets are available through the
[City of Berkeley police data page](https://berkeleyca.gov/safety-health/police/data-crime-calls-service-stops-and-use-force).

| Dataset | Raw input expected by notebook 01 |
| --- | --- |
| Calls for Service | `data/raw/callsforservice_csv.csv` |
| Arrests Log | `data/raw/Arrests_Log.csv` |
| Police Stop Data | `data/raw/Berkeley_PD_Stop_Data_2024-Current.csv` |

The repository includes processed snapshots in `data/processed/`. These
snapshots support reproduction of the downstream analyses. Fresh raw exports
may contain different records, especially for the rolling Arrests Log.

## Project files

| Path | Purpose |
| --- | --- |
| `01_data_preparation.ipynb` | Cleans raw files and saves processed datasets |
| `02_temporal_patterns.ipynb` | Compares temporal patterns and produces figures |
| `03_statistical_analysis.ipynb` | Runs exploratory statistical and sensitivity analyses |
| `main.ipynb` | Summarizes and interprets the results |
| `functions.py`, `tests/` | Shared functions and their tests |
| `figures/`, `results/` | Saved plots and summary tables |

## Setup and testing

Install Conda and make. Then run these commands in a terminal:

```bash
git clone https://github.com/UCB-stat159-f26/final-project-3-team-11.git
cd final-project-3-team-11
make env
conda run -n stat159-final-project python -m pytest -q
```

`make env` creates or updates the `stat159-final-project` environment and
registers its Jupyter kernel.

## Run the analysis

To use the committed processed snapshots, open notebooks `02` and `03` in
Jupyter with the `stat159-final-project` kernel. Open `main.ipynb` to read the
report.

To rebuild from the raw inputs, place the three source exports at the paths
listed above and run:

```bash
make all
```

The Makefile executes notebooks `01`, `02`, `03`, and `main.ipynb` in that
order, then runs the remaining root-level notebooks. Execution updates the
notebook files in place.

## Licensing

- **Code.** The team's original project code, including analysis scripts,
  tests, and code cells in notebooks, is licensed under the
  [MIT License](LICENSE).
- **Report text and figures.** The team's original report text and figures
  are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  Please credit Jason Chang, Jeremy Cai, Rita Liao and link to this repository when reusing
  these materials.
- **Source data.** Calls for Service, Arrests Log, and Police Stop Data come
  from the [City of Berkeley's police data page](https://berkeleyca.gov/safety-health/police/data-crime-calls-service-stops-and-use-force).
  The City describes reuse and redistribution of portal data on its
  [Open Data Portal page](https://berkeleyca.gov/your-government/public-records/open-data-portal).
  The processed datasets contain records derived from these City sources.
