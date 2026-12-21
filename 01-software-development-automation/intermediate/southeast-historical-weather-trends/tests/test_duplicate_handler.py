
"""Tests for duplicate detection and handling."""

import sys
from pathlib import Path
import unittest

PROJECT_SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(PROJECT_SRC))

from weather_reporting.duplicate_handler import (  # pyright: ignore[reportMissingImports]
    DuplicateHandlingError,
    detect_duplicates,
    apply_duplicate_policy,
    process_duplicates,
)


def make_observation(
    station_id="USW00003812",
    date="2024-01-15",
    tmax=12.0,
    tmin=3.0,
    prcp=5.0,
    tmax_attributes=None,
    tmin_attributes=None,
    prcp_attributes=None,
):
    """Create a normalized observation for testing."""

    default_attributes = {
        "mflag": None,
        "qflag": None,
        "sflag": "W",
        "observation_time": None,
    }

    return {
        "station_id": station_id,
        "date": date,
        "tmax_c": tmax,
        "tmin_c": tmin,
        "prcp_mm": prcp,
        "tmax_attributes": (
            tmax_attributes or default_attributes.copy()
        ),
        "tmin_attributes": (
            tmin_attributes or default_attributes.copy()
        ),
        "prcp_attributes": (
            prcp_attributes or default_attributes.copy()
        ),
        "validation": {
            "measurements": {
                "TMAX": {
                    "is_valid": True,
                    "eligible": True,
                    "issues": [],
                },
                "TMIN": {
                    "is_valid": True,
                    "eligible": True,
                    "issues": [],
                },
                "PRCP": {
                    "is_valid": True,
                    "eligible": True,
                    "issues": [],
                },
            }
        },
    }


class TestDuplicateDetection(unittest.TestCase):

    def test_no_duplicates_returns_empty_list(self):
        observations = [
            make_observation(),
            make_observation(date="2024-01-16"),
        ]

        result = detect_duplicates(observations)

        self.assertEqual(result, [])

    def test_identical_duplicates_are_classified(self):
        observations = [
            make_observation(),
            make_observation(),
        ]

        result = detect_duplicates(observations)

        self.assertEqual(len(result), 3)
        self.assertTrue(
            all(
                group["classification"] == "identical"
                for group in result
            )
        )

    def test_different_values_are_conflicting(self):
        observations = [
            make_observation(tmax=12.0),
            make_observation(tmax=15.0),
        ]

        result = detect_duplicates(observations)

        tmax_group = next(
            group for group in result
            if group["measurement"] == "TMAX"
        )

        self.assertEqual(
            tmax_group["classification"],
            "conflicting",
        )

    def test_different_attributes_are_conflicting(self):
        observations = [
            make_observation(
                tmax_attributes={
                    "mflag": None,
                    "qflag": None,
                    "sflag": "W",
                    "observation_time": None,
                }
            ),
            make_observation(
                tmax_attributes={
                    "mflag": "T",
                    "qflag": None,
                    "sflag": "W",
                    "observation_time": None,
                }
            ),
        ]

        result = detect_duplicates(observations)

        tmax_group = next(
            group for group in result
            if group["measurement"] == "TMAX"
        )

        self.assertEqual(
            tmax_group["classification"],
            "conflicting",
        )

    def test_duplicate_groups_are_scoped_by_station_and_date(self):
        observations = [
            make_observation(),
            make_observation(),
            make_observation(station_id="USW00013874"),
            make_observation(date="2024-01-16"),
        ]

        result = detect_duplicates(observations)

        self.assertEqual(len(result), 3)

        self.assertTrue(
            all(
                group["record_indices"] == [0, 1]
                for group in result
            )
        )

    def test_invalid_observation_list_raises_error(self):
        with self.assertRaises(DuplicateHandlingError):
            detect_duplicates("not a list")

    def test_invalid_observation_record_raises_error(self):
        with self.assertRaises(DuplicateHandlingError):
            detect_duplicates([make_observation(), "invalid"])


class TestDuplicatePolicies(unittest.TestCase):

    def test_standard_policy_keeps_one_identical_instance(self):
        observations = [
            make_observation(),
            make_observation(),
        ]

        result = process_duplicates(
            observations,
            policy="standard",
        )

        processed = result["observations"]

        self.assertTrue(
            processed[0]["validation"]["measurements"]["TMAX"]["eligible"]
        )
        self.assertFalse(
            processed[1]["validation"]["measurements"]["TMAX"]["eligible"]
        )

        self.assertEqual(
            result["summary"]["identical_groups"],
            3,
        )

    def test_standard_policy_excludes_conflicting_group(self):
        observations = [
            make_observation(tmax=12.0, tmin=3.0, prcp=5.0),
            make_observation(tmax=15.0, tmin=3.0, prcp=5.0),
        ]

        result = process_duplicates(
            observations,
            policy="standard",
        )

        processed = result["observations"]

        # Both TMAX records are excluded because their values conflict.
        for record in processed:
            self.assertFalse(
            record["validation"]["measurements"]["TMAX"]["eligible"]
        )

        # Identical TMIN and PRCP groups retain one analytical instance.
        for measurement in ("TMIN", "PRCP"):
            self.assertTrue(
                processed[0]["validation"]["measurements"][measurement]["eligible"]
        )
            self.assertFalse(
                processed[1]["validation"]["measurements"][measurement]["eligible"]
        )

        # Verify the expected group classifications.
        self.assertEqual(result["summary"]["conflicting_groups"], 1)
        self.assertEqual(result["summary"]["identical_groups"], 2)    

    def test_strict_policy_excludes_all_identical_duplicates(self):
        observations = [
            make_observation(),
            make_observation(),
        ]

        result = process_duplicates(
            observations,
            policy="strict",
        )

        for record in result["observations"]:
            for measurement in ("TMAX", "TMIN", "PRCP"):
                self.assertFalse(
                    record["validation"]["measurements"][measurement]["eligible"]
                )

    def test_original_observations_are_preserved(self):
        observations = [
            make_observation(),
            make_observation(),
        ]

        original_copy = [
            record.copy()
            for record in observations
        ]

        process_duplicates(observations)

        self.assertEqual(observations, original_copy)

    def test_unsupported_policy_raises_error(self):
        observations = [
            make_observation(),
            make_observation(),
        ]

        with self.assertRaises(DuplicateHandlingError):
            process_duplicates(
                observations,
                policy="unsupported",
            )

    def test_invalid_duplicate_record_index_raises_error(self):
        observations = [
            make_observation(),
        ]

        duplicate_groups = [{
            "station_id": "USW00003812",
            "date": "2024-01-15",
            "measurement": "TMAX",
            "classification": "conflicting",
            "record_indices": [0, 5],
        }]

        with self.assertRaises(DuplicateHandlingError):
            apply_duplicate_policy(
                observations,
                duplicate_groups,
                policy="standard",
            )


if __name__ == "__main__":
    unittest.main()
