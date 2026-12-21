
"""Tests for NOAA observation normalization."""

import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIRECTORY = PROJECT_ROOT / "src"

if str(SRC_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(SRC_DIRECTORY))

from weather_reporting.normalizer import (
    NormalizationError,
    normalize_record,
    normalize_records,
)


class TestNOAANormalizer(unittest.TestCase):

    def setUp(self):
        self.raw_record = {
            "DATE": "2024-01-15",
            "STATION": "USW00003820",
            "TMAX": "18.5",
            "TMAX_ATTRIBUTES": ",,,1500",
            "TMIN": "7.2",
            "TMIN_ATTRIBUTES": ",,,0600",
            "PRCP": "0.0",
            "PRCP_ATTRIBUTES": ",,,0700",
        }

    def test_measurements_are_converted_to_numeric_values(self):
        record = normalize_record(self.raw_record)

        self.assertEqual(record["tmax_c"], 18.5)
        self.assertEqual(record["tmin_c"], 7.2)
        self.assertEqual(record["prcp_mm"], 0.0)

    def test_date_is_converted_to_date_object(self):
        from datetime import date

        record = normalize_record(self.raw_record)

        self.assertEqual(record["date"], date(2024, 1, 15))

    def test_original_source_record_is_preserved(self):
        record = normalize_record(self.raw_record)

        self.assertEqual(record["source_record"], self.raw_record)

    def test_missing_measurement_remains_none(self):
        source = dict(self.raw_record)
        source.pop("TMAX")

        record = normalize_record(source)

        self.assertIsNone(record["tmax_c"])

    def test_attribute_positions_are_preserved(self):
        source = dict(self.raw_record)
        source["PRCP_ATTRIBUTES"] = "T,,W,0700"

        record = normalize_record(source)
        attributes = record["prcp_attributes"]

        self.assertEqual(attributes["mflag"], "T")
        self.assertIsNone(attributes["qflag"])
        self.assertEqual(attributes["sflag"], "W")
        self.assertEqual(attributes["observation_time"], "0700")

    def test_trace_precipitation_is_identified(self):
        source = dict(self.raw_record)
        source["PRCP_ATTRIBUTES"] = "T,,W,0700"

        record = normalize_record(source)

        self.assertEqual(record["prcp_mm"], 0.0)
        self.assertTrue(record["prcp_is_trace"])

    def test_ordinary_zero_precipitation_is_not_trace(self):
        record = normalize_record(self.raw_record)

        self.assertEqual(record["prcp_mm"], 0.0)
        self.assertFalse(record["prcp_is_trace"])

    def test_missing_attributes_are_reported(self):
        source = dict(self.raw_record)
        source.pop("TMAX_ATTRIBUTES")

        record = normalize_record(source)

        self.assertFalse(
            record["tmax_attributes"]["attributes_available"]
        )
        self.assertTrue(record["tmax_normalization_issues"])

    def test_invalid_numeric_value_is_reported(self):
        source = dict(self.raw_record)
        source["TMAX"] = "not-a-number"

        record = normalize_record(source)

        self.assertIsNone(record["tmax_c"])
        self.assertTrue(record["tmax_normalization_issues"])

    def test_invalid_date_is_reported(self):
        source = dict(self.raw_record)
        source["DATE"] = "2024-99-99"

        record = normalize_record(source)

        self.assertIsNone(record["date"])
        self.assertTrue(record["normalization_issues"])

    def test_non_object_record_is_rejected(self):
        with self.assertRaises(NormalizationError):
            normalize_record("not a record")

    def test_record_collection_must_be_a_list(self):
        with self.assertRaises(NormalizationError):
            normalize_records({"DATE": "2024-01-15"})


if __name__ == "__main__":
    unittest.main()
