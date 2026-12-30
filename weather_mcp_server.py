from mcp.server.fastmcp import FastMCP
import requests
import os
from typing import Any

from dotenv import load_dotenv
load_dotenv()

mcp = FastMCP("Weather Server")

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
API_BASE_URL = "https://api.openweathermap.org/data/2.5"
REQUEST_TIMEOUT = 15


def _fetch_weather(endpoint: str, city: str) -> dict[str, Any]:
    if not OPENWEATHER_API_KEY:
        raise RuntimeError("OPENWEATHER_API_KEY is not configured")

    response = requests.get(
        f"{API_BASE_URL}/{endpoint}",
        params={
            "q": city,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric",
        },
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    return response.json()

@mcp.tool()
def get_current_weather(city: str) -> dict[str, Any]:
    data = _fetch_weather("weather", city)

    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"]
    }

@mcp.tool()
def get_forecast(city: str) -> dict[str, Any]:
    data = _fetch_weather("forecast", city)

    forecast = []

    # Return the first five forecast entries.
    for item in data["list"][:5]:

        forecast.append(
            {
            "datetime": item["dt_txt"],
            "temperature": item["main"]["temp"],
            "weather": item["weather"][0]["description"],
            }
        )

    return {
        "city": city,
        "forecast": forecast
    }

if __name__ == "__main__":
    mcp.run()