import unittest
from unittest.mock import Mock, patch

import requests

import weather_mcp_server


class WeatherServerTests(unittest.TestCase):
    def test_current_weather_parses_api_response(self):
        response = Mock()
        response.json.return_value = {
            "name": "Mysore",
            "main": {"temp": 28, "feels_like": 30, "humidity": 65},
            "weather": [{"description": "clear sky"}],
            "wind": {"speed": 3.5},
        }

        with (
            patch.object(weather_mcp_server, "OPENWEATHER_API_KEY", "test-key"),
            patch.object(
                weather_mcp_server.requests, "get", return_value=response
            ) as get,
        ):
            result = weather_mcp_server.get_current_weather("Mysore")

        self.assertEqual(result["city"], "Mysore")
        self.assertEqual(result["temperature"], 28)
        get.assert_called_once_with(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": "Mysore", "appid": "test-key", "units": "metric"},
            timeout=weather_mcp_server.REQUEST_TIMEOUT,
        )
        response.raise_for_status.assert_called_once_with()

    def test_forecast_api_error_is_raised(self):
        response = Mock()
        response.raise_for_status.side_effect = requests.HTTPError("401 Unauthorized")

        with (
            patch.object(weather_mcp_server, "OPENWEATHER_API_KEY", "test-key"),
            patch.object(
                weather_mcp_server.requests, "get", return_value=response
            ),
            self.assertRaises(requests.HTTPError),
        ):
            weather_mcp_server.get_forecast("Mysore")

        response.json.assert_not_called()

    def test_missing_api_key_is_reported(self):
        with (
            patch.object(weather_mcp_server, "OPENWEATHER_API_KEY", None),
            self.assertRaisesRegex(RuntimeError, "OPENWEATHER_API_KEY"),
        ):
            weather_mcp_server.get_forecast("Mysore")


if __name__ == "__main__":
    unittest.main()
