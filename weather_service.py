import requests
import pandas as pd

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Depositing rime fog", 51: "Light drizzle",
    53: "Moderate drizzle", 55: "Dense drizzle", 56: "Freezing drizzle",
    57: "Dense freezing drizzle", 61: "Slight rain", 63: "Moderate rain",
    65: "Heavy rain", 66: "Light freezing rain", 67: "Heavy freezing rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
    77: "Snow grains", 80: "Slight rain showers", 81: "Moderate rain showers",
    82: "Violent rain showers", 85: "Slight snow showers",
    86: "Heavy snow showers", 95: "Thunderstorm",
    96: "Thunderstorm with slight hail", 99: "Thunderstorm with heavy hail",
}


def geocode_city(city: str):
    response = requests.get(
        GEOCODING_URL,
        params={"name": city, "count": 1, "language": "en", "format": "json"},
        timeout=15,
    )
    response.raise_for_status()
    results = response.json().get("results", [])
    if not results:
        return None
    place = results[0]
    return {
        "name": place["name"],
        "country": place.get("country", ""),
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "timezone": place.get("timezone", "auto"),
    }


def get_forecast(latitude: float, longitude: float, days: int = 5):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m", "relative_humidity_2m", "apparent_temperature",
            "is_day", "precipitation", "weather_code", "wind_speed_10m",
        ],
        "daily": [
            "weather_code", "temperature_2m_max", "temperature_2m_min",
            "precipitation_probability_max", "precipitation_sum",
            "wind_speed_10m_max",
        ],
        "forecast_days": days,
        "timezone": "auto",
    }
    response = requests.get(FORECAST_URL, params=params, timeout=20)
    response.raise_for_status()
    data = response.json()
    daily = data.get("daily", {})
    codes = daily.get("weather_code", [])
    daily["condition"] = [WEATHER_CODES.get(code, "Unknown") for code in codes]
    return data


def describe_current(current):
    code = current.get("weather_code")
    condition = WEATHER_CODES.get(code, "Weather conditions unavailable")
    temp = current.get("temperature_2m", "unknown")
    rain = current.get("precipitation", 0)
    return f"Current conditions: **{condition}**, around **{temp} °C**. Current precipitation: **{rain} mm**."


def format_daily_forecast(data):
    daily = data["daily"]
    conditions = daily.get("condition", [])
    codes = daily.get("weather_code", [])
    rows = []
    for i, date in enumerate(daily["time"]):
        if i < len(conditions):
            condition = conditions[i]
        elif i < len(codes):
            condition = WEATHER_CODES.get(codes[i], "Unknown")
        else:
            condition = "Unknown"
        rows.append({
            "Date": date,
            "Condition": condition,
            "Min (°C)": daily["temperature_2m_min"][i],
            "Max (°C)": daily["temperature_2m_max"][i],
            "Rain chance (%)": daily["precipitation_probability_max"][i],
        })
    return pd.DataFrame(rows)
