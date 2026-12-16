
"""Automated tests for station and application configuration."""

import json
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIRECTORY = PROJECT_ROOT / "src"

if str(SRC_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(SRC_DIRECTORY))

from weather_reporting.config_loader import (
    ConfigurationError,
    load_stations,
)
from weather_reporting.settings_loader import (
    load_settings,
    validate_settings,
)


class TestStationConfiguration(unittest.TestCase):

    def test_station_registry_loads(self):
        stations = load_stations()

        self.assertEqual(len(stations), 8)

    def test_station_ids_are_unique(self):
        stations = load_stations()

        station_ids = [
            station["station_id"] for station in stations
        ]

        self.assertEqual(len(station_ids), len(set(station_ids)))

    def test_duplicate_station_ids_are_rejected(self):
        stations = load_stations()
        duplicate_configuration = {
            "stations": [stations[0], stations[0]]
        }

        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "stations.json"

            file_path.write_text(
                json.dumps(duplicate_configuration),
                encoding="utf-8",
            )

            with self.assertRaises(ConfigurationError):
                load_stations(file_path)


class TestApplicationSettings(unittest.TestCase):

    def test_settings_load_successfully(self):
        settings = load_settings()

        self.assertEqual(
            settings["noaa"]["dataset"],
            "daily-summaries",
        )

        self.assertEqual(
            settings["retrieval"]["batching"],
            "annual",
        )

    def test_all_reporting_intervals_are_configured(self):
        settings = load_settings()

        self.assertEqual(
            set(settings["reporting"]["default_intervals"]),
            {"daily", "weekly", "monthly", "annual"},
        )

    def test_invalid_batching_is_rejected(self):
        settings = load_settings()
        settings["retrieval"]["batching"] = "monthly"

        with self.assertRaises(ConfigurationError):
            validate_settings(settings)

    def test_invalid_reporting_interval_is_rejected(self):
        settings = load_settings()
        settings["reporting"]["default_intervals"] = ["weekly", "hourly"]

        with self.assertRaises(ConfigurationError):
            validate_settings(settings)


if __name__ == "__main__":
    unittest.main()
