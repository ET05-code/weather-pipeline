import sqlite3
import sys
from pathlib import Path

import pandas as pd

# Let the tests import our modules from the project folder.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from load import load
from transform import clean, to_dataframe


def make_raw():
    """A tiny fake API response with 3 hourly rows."""
    return {
        "hourly": {
            "time": ["2026-12-11T00:00", "2026-12-11T01:00", "2026-12-11T02:00"],
            "temperature_2m": [20.0, 21.0, 22.0],
            "relative_humidity_2m": [80, 81, 82],
            "precipitation": [0.0, 0.1, 0.0],
        }
    }


def test_to_dataframe_renames_columns_and_adds_city():
    df = to_dataframe("Berlin", make_raw())
    assert list(df.columns) == [
        "city", "time", "temperature_c", "humidity_pct", "precipitation_mm",
    ]
    assert (df["city"] == "Berlin").all()
    assert len(df) == 3
    assert pd.api.types.is_datetime64_any_dtype(df["time"])


def test_clean_drops_missing_values():
    raw = make_raw()
    raw["hourly"]["temperature_2m"][1] = None
    assert len(clean(to_dataframe("Berlin", raw))) == 2


def test_clean_drops_impossible_values():
    raw = make_raw()
    raw["hourly"]["temperature_2m"][0] = 999       # impossible temperature
    raw["hourly"]["relative_humidity_2m"][2] = 150  # impossible humidity
    assert len(clean(to_dataframe("Berlin", raw))) == 1


def test_load_twice_creates_no_duplicates(tmp_path):
    db_file = str(tmp_path / "test.db")
    df = clean(to_dataframe("Berlin", make_raw()))
    load(df, db_file)
    load(df, db_file)
    conn = sqlite3.connect(db_file)
    count = conn.execute("SELECT COUNT(*) FROM hourly_weather").fetchone()[0]
    conn.close()
    assert count == 3