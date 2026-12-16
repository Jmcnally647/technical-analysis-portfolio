
"""Tests for normalized weather observation validation."""

import sys
import unittest
from datetime import date
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIRECTORY = PROJECT_ROOT / "src"

if str(SRC_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(SRC_DIRECTORY))

from weather_reporting.normalizer import normalize_record
from weather_reporting.validator import validate_observations


class TestWeatherDataValidator(unittest.TestCase):

    def setUp(self):
        raw_record = {
            "DATE": "2024-01-15",
            "STATION": "USW00003820",
            "TMAX": "18.5",
            "TMAX_ATTRIBUTES": ",,,1500",
            "TMIN": "7.2",
            "TMIN_ATTRIBUTES": ",,,0600",
            "PRCP": "0.0",
            "PRCP_ATTRIBUTES": ",,,0700",
        }

        self.record = normalize_record(raw_record)

    def validate_one(self, record=None, **kwargs):
        return validate_observations(
            [record or self.record],
            expected_station_id="USW00003820",
            **kwargs,
        )[0]

    def test_valid_observations_are_eligible(self):
        record = self.validate_one()

        for measurement in ("TMAX", "TMIN", "PRCP"):
            result = record["validation"]["measurements"][measurement]

            self.assertTrue(result["is_valid"])
            self.assertTrue(result["eligible"])

    def test_missing_measurement_is_not_eligible(self):
        self.record["tmax_c"] = None

        record = self.validate_one()
        result = record["validation"]["measurements"]["TMAX"]

        self.assertTrue(result["is_valid"])
        self.assertFalse(result["eligible"])

    def test_quality_flag_excludes_only_affected_measurement(self):
        self.record["tmax_attributes"]["qflag"] = "X"

        record = self.validate_one()
        results = record["validation"]["measurements"]

        self.assertFalse(results["TMAX"]["eligible"])
        self.assertTrue(results["TMIN"]["eligible"])
        self.assertTrue(results["PRCP"]["eligible"])

    def test_source_flag_does_not_exclude_measurement(self):
        self.record["tmax_attributes"]["sflag"] = "W"

        record = self.validate_one()
        result = record["validation"]["measurements"]["TMAX"]

        self.assertTrue(result["eligible"])

    def test_temperature_relationship_is_validated(self):
        self.record["tmax_c"] = 5.0
        self.record["tmin_c"] = 10.0

        record = self.validate_one()
        results = record["validation"]["measurements"]

        self.assertFalse(results["TMAX"]["is_valid"])
        self.assertFalse(results["TMIN"]["is_valid"])
        self.assertTrue(results["PRCP"]["eligible"])

    def test_negative_precipitation_is_invalid(self):
        self.record["prcp_mm"] = -1.0

        record = self.validate_one()
        result = record["validation"]["measurements"]["PRCP"]

        self.assertFalse(result["is_valid"])
        self.assertFalse(result["eligible"])

    def test_wrong_station_is_rejected(self):
        self.record["station_id"] = "WRONG-STATION"

        record = self.validate_one()

        self.assertTrue(record["validation"]["record_issues"])

        for result in record["validation"]["measurements"].values():
            self.assertFalse(result["eligible"])

    def test_observation_before_requested_range_is_rejected(self):
        record = self.validate_one(
            start_date="2024-02-01",
            end_date="2024-02-29",
        )

        self.assertTrue(record["validation"]["record_issues"])

        for result in record["validation"]["measurements"].values():
            self.assertFalse(result["eligible"])

    def test_observation_inside_requested_range_is_accepted(self):
        record = self.validate_one(
            start_date="2024-01-01",
            end_date="2024-01-31",
        )

        self.assertFalse(record["validation"]["record_issues"])

        for result in record["validation"]["measurements"].values():
            self.assertTrue(result["eligible"])

    def test_input_observation_is_not_modified(self):
        original_value = self.record["tmax_c"]

        self.validate_one()

        self.assertEqual(self.record["tmax_c"], original_value)

    def test_malformed_measurement_is_invalid(self):
        self.record["tmax_c"] = None
        self.record["tmax_normalization_issues"] = [
            "TMAX: invalid numeric value 'bad'."
        ]

        record = self.validate_one()
        result = record["validation"]["measurements"]["TMAX"]

        self.assertFalse(result["is_valid"])
        self.assertFalse(result["eligible"])

if __name__ == "__main__":
    unittest.main()
