# uk-energy-mix-pipeline

UK Energy Mix Pipeline Portfolio Project. A project building an end-to-end data pipeline ingesting open source UK energy generation, cost, carbon intensity and weather data. Ingested with Python, transformed in DuckDB and presented in Power BI. The pipeline will run un-attended, handle failure and cover everything upstream of Power BI.

## Status

### Done

Ingestion scripts written in Python with associated tests to fetch JSON data from the NESO Carbon Intensity API and the NESO Data Portal API (CKAN & Datastore API). Uses requests to fetch data, retries with tenacity, a validation gate that checks each payload before it is written, argparse for the CLI, and logging. A bash backfill script fetches historic data for the Carbon Intensity API while the NESO Data Portal accepts a range of dates (both ends inclusive).

### Next

- Carbon Intensity API date range
- Elexon API
- DuckDB transformations

## Data Sources

| Source | Endpoint | Grain | Refresh cadence | Licence |
|---|---|---|---|---|
| NESO Carbon Intensity | `api.carbonintensity.org.uk/intensity/date/{date}` | Half-hourly | TBD | "Carbon Intensity API" by NESO, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| NESO Data Portal | `api.neso.energy/api/3/action/datastore_search_sql` | Half-hourly | TBD | "NESO Data Portal " by NESO [National Energy SO Open Data Licence v1.0](https://www.neso.energy/data-portal/neso-open-licence) | 

## Design Notes

### Time and clock changes

Times from the Carbon Intensity API are in UTC. March clock change day returns 46 records while October clock change day returns 50 records. A normal day returns 48. A validation function ensures that the record fetched contains one of these amounts. UTC will be converted to Europe/London.

## Getting Started

### Prerequisites
- [uv](https://docs.astral.sh/uv/) - handles Python version and dependencies
- Git

Python 3.13 is pinned in `.python-version`; uv will install it if you don't have it.

### Setup

Clone and install:

```bash
git clone https://github.com/ajdjones4/uk-energy-mix-pipeline.git
cd uk-energy-mix-pipeline
uv sync
```

Verify the installation:

```bash
uv run python -c "import uk_energy_mix; print('ok')"
uv run pytest
```

## Usage

Ingest carbon intensity data (defaults to TRAILING_WINDOW up to yesterday inclusive):

```bash
uv run python -m uk_energy_mix.ingest.carbon_intensity --start YYYY-MM-DD --end YYYY-MM-DD
```

Ingest neso generation data (defaults to TRAILING_WINDOW up to yesterday inclusive, deafult Dataset is ALL):

```bash
uv run python -m uk_energy_mix.ingest.neso --dataset --start YYYY-MM-DD --end YYYY-MM-DD
```

Raw responses land in `data/raw/<source>/<dataset>/<ingest_date=>/<date>.json`. Re-running a date overwrites its file, so backfills are idempotent.

## Development

```bash
uv run ruff check . && uv run ruff format .
uv run pytest
```

## Acknowledgements

This project was built as an example learning project with the help of [Claude](https://claude.ai) (Anthropic). Claude was used to help debug code, provide targetted learning resources and advise on a roadmap and next-steps. All design decisions and implementations are my own.