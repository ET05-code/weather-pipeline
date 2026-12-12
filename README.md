# Weather Data Pipeline
![tests](https://github.com/ET05-code/weather-pipeline/actions/workflows/tests.yml/badge.svg)
A small ETL pipeline that pulls hourly weather data for five cities, cleans it
with pandas, loads it into SQLite, and answers questions with SQL.

Cities: Yaoundé, Douala, Chandigarh, Berlin, Dublin.

## How it works

```
Open-Meteo API  ->  fetch_weather.py  ->  transform.py  ->  load.py  ->  SQLite (weather.db)
   (JSON)             (extract)           (clean)          (load)         queries.py (SQL)
```

- **Extract:** `fetch_weather.py` calls the Open-Meteo forecast API.
- **Transform:** `transform.py` builds one pandas table, renames columns with
  units, parses timestamps, and removes missing or impossible values.
- **Load:** `load.py` writes to SQLite. Re-running it does not create
  duplicates, because `(city, time)` is the primary key.
- **Analyse:** `queries.py` runs example SQL queries.

## Setup

```bash
python -m venv .venv
source .venv/Scripts/activate     # Windows Git Bash; use .venv/bin/activate on Mac/Linux
pip install -r requirements.txt
```

## Usage

```bash
python run_pipeline.py    # fetch, clean and load
python queries.py         # run the example SQL queries
python -m pytest -q       # run the tests
```

## Tests

Tests use small fake data, so they run offline. They cover column renaming,
removal of missing and impossible values, and a check that loading twice does
not duplicate rows.

## Data source

Weather data from [Open-Meteo](https://open-meteo.com/), licensed under
CC BY 4.0, free for non-commercial use.

## What I learned / next steps
- Creating, Traversing and making edits to tables using SQL.
- Using Python to manage Data and datasets
- Implementing and using Pandas 

Built by Fon Hope McNsofon.

