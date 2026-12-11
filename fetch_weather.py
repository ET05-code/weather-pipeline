"""Lesson 1: fetch hourly weather for a few cities from the Open-Meteo API."""
import requests

API_URL = "https://api.open-meteo.com/v1/forecast"

CITIES = {
    "Yaounde": (3.848, 11.502),
    "Douala": (4.0511, 9.7679),
    "Chandigarh": (30.7333, 76.7794),
    "Berlin": (52.52, 13.405),
    "Dublin": (53.3498, -6.2603),
}


def fetch_city(lat, lon):
    """Ask the API for hourly weather and return the parsed JSON (a dict)."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation",
        "timezone": "auto",
    }
    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()  # stops with a clear error if the request failed
    return response.json()


def main():
    for city, (lat, lon) in CITIES.items():
        data = fetch_city(lat, lon)
        hourly = data["hourly"]
        print(f"\n{city}: {len(hourly['time'])} hourly rows")
        for i in range(3):
            print(hourly["time"][i], hourly["temperature_2m"][i], "C")


if __name__ == "__main__":
    main()
