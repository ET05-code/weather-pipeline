"""Lesson 2: turn the raw API data into one clean pandas table."""
import pandas as pd

from fetch_weather import CITIES, fetch_city

MEASUREMENTS = ["temperature_c", "humidity_pct", "precipitation_mm"]


def to_dataframe(city, data):
    """Convert one city's raw JSON (a dict) into a DataFrame."""
    df = pd.DataFrame(data["hourly"])
    df = df.rename(
        columns={
            "temperature_2m": "temperature_c",
            "relative_humidity_2m": "humidity_pct",
            "precipitation": "precipitation_mm",
        }
    )
    df["time"] = pd.to_datetime(df["time"])
    df.insert(0, "city", city)
    return df


def clean(df):
    """Drop rows with missing or impossible values."""
    df = df.dropna(subset=MEASUREMENTS)
    df = df[df["temperature_c"].between(-60, 60)]
    df = df[df["humidity_pct"].between(0, 100)]
    df = df[df["precipitation_mm"] >= 0]
    return df.reset_index(drop=True)


def build_table():
    frames = []
    for city, (lat, lon) in CITIES.items():
        raw = fetch_city(lat, lon)
        frames.append(to_dataframe(city, raw))
    return clean(pd.concat(frames, ignore_index=True))


if __name__ == "__main__":
    table = build_table()
    print(table.head())
    print("\nShape (rows, columns):", table.shape)
    summary = table.groupby("city")["temperature_c"].agg(["min", "max", "mean"])
    print("\n", summary.round(1))
    table.to_csv("weather_clean.csv", index=False)
    print("\nSaved weather_clean.csv")