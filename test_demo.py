import unittest
from unittest.mock import patch

import demo


class SalesIQDemoTests(unittest.TestCase):
    def test_germany_acceptance(self):
        self.assertEqual(demo.compare(" de ", "v1"), {
            "market": "DE", "version": "V1", "status": "success",
            "actual_units": 7800, "forecast_units": 9000,
            "variance_units": -1200, "attainment_pct": "86.67",
        })

    def test_aliases_without_data(self):
        for alias, market in (("UK", "GB"), ("UAE", "AE")):
            with self.subTest(alias=alias):
                self.assertEqual(demo.compare(alias, "V1"), {
                    "market": market, "version": "V1", "status": "no_data",
                })

    def test_missing_forecast_is_not_a_zero_forecast(self):
        result = demo.compare("DE", "V2")
        self.assertEqual(result["status"], "incomplete_data")
        self.assertIsNone(result["forecast_units"])
        self.assertNotIn("variance_units", result)

    def test_zero_forecast_does_not_divide_by_zero(self):
        with patch.dict(demo.FORECASTS, {("DE", "V2"): 0}):
            result = demo.compare("DE", "V2")
            self.assertEqual(result["variance_units"], 7800)
            self.assertIsNone(result["attainment_pct"])

    def test_unknown_market_is_not_empty_data(self):
        self.assertEqual(demo.compare("ZZ", "V1")["status"], "unsupported_market")
