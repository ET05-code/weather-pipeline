"""Lesson 3: store the clean table in a SQLite database."""

import os
import sqlite3
from pathlib import Path
import sqlite3

from transform import build_table

DB_PATH = os.environ.get("WEATHER_DB", "weather.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS hourly_weather (
    city             TEXT NOT NULL,
    time             TEXT NOT NULL,
    temperature_c    REAL,
    humidity_pct     REAL,
    precipitation_mm REAL,
    PRIMARY KEY (city, time)
);
"""


def load(df, db_path=DB_PATH):
    """Write the DataFrame to SQLite. Safe to run many times: no duplicates."""
    rows = [
        (r.city, r.time.isoformat(), r.temperature_c, r.humidity_pct, r.precipitation_mm)
        for r in df.itertuples(index=False)
    ]
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    try:
        with conn:  # commits if everything succeeds, rolls back if not
            conn.execute(SCHEMA)
            conn.executemany(
                "INSERT OR REPLACE INTO hourly_weather VALUES (?, ?, ?, ?, ?)", rows
            )
    finally:
        conn.close()
    return len(rows)


if __name__ == "__main__":
    count = load(build_table())
    print(f"Loaded {count} rows into {DB_PATH}")