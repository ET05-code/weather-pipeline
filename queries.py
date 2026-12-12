"""Lesson 3: ask questions of the data with SQL."""
import sqlite3

import pandas as pd

from load import DB_PATH

QUERIES = {
    "Average temperature and humidity per city": """
        SELECT city,
               ROUND(AVG(temperature_c), 1) AS avg_temp_c,
               ROUND(AVG(humidity_pct), 0)  AS avg_humidity
        FROM hourly_weather
        GROUP BY city
        ORDER BY avg_temp_c DESC;
    """,
    "Total rain per city": """
        SELECT city, ROUND(SUM(precipitation_mm), 1) AS total_rain_mm
        FROM hourly_weather
        GROUP BY city
        ORDER BY total_rain_mm DESC;
    """,
    "Hottest hour in each city": """
        SELECT city, time, temperature_c
        FROM hourly_weather AS h
        WHERE temperature_c = (
            SELECT MAX(temperature_c) FROM hourly_weather WHERE city = h.city
        )
        ORDER BY temperature_c DESC;
    """,
}

if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    pd.set_option("display.width", 120)
    for title, sql in QUERIES.items():
        print(f"\n== {title} ==")
        print(pd.read_sql_query(sql, conn).to_string(index=False))
    conn.close()