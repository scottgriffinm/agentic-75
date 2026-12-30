import unittest

import forecasts
import weather


class ForecastTests(unittest.TestCase):
    def setUp(self):
        forecasts.clear()
        weather.clear()

    def test_shows_the_forecast(self):
        self.assertEqual(forecasts.forecast("Paris"), {"city": "Paris", "high": 21})

    def test_saves_the_forecast(self):
        forecasts.forecast("Paris")
        forecasts.forecast("Paris")
        self.assertEqual(weather.asked, ["Paris"])

    def test_cities_are_separate(self):
        forecasts.forecast("Paris")
        self.assertEqual(forecasts.forecast("Oslo")["city"], "Oslo")
