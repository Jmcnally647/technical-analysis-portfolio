
"""Automated tests for NOAA API retrieval and date batching."""

import copy
import sys
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import Mock

import requests


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIRECTORY = PROJECT_ROOT / "src"

if str(SRC_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(SRC_DIRECTORY))

from weather_reporting.noaa_client import (  # pyright: ignore[reportMissingImports]
    NOAAAPIError,
    NOAAClient,
    build_annual_date_ranges,
)
from weather_reporting.settings_loader import load_settings  # pyright: ignore[reportMissingImports]


class FakeResponse:
    """Provide a lightweight simulated HTTP response."""

    def __init__(self, status_code=200, data=None):
        self.status_code = status_code
        self.data = data if data is not None else []

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.exceptions.HTTPError(
                f"HTTP {self.status_code}",
                response=self,
            )

    def json(self):
        return self.data


class TestAnnualDateRanges(unittest.TestCase):

    def test_single_year_range(self):
        ranges = build_annual_date_ranges(
            "2024-02-01",
            "2024-11-30",
        )

        self.assertEqual(
            ranges,
            [(date(2024, 2, 1), date(2024, 11, 30))],
        )

    def test_multiple_year_range(self):
        ranges = build_annual_date_ranges(
            "2023-10-15",
            "2025-03-10",
        )

        self.assertEqual(
            ranges,
            [
                (date(2023, 10, 15), date(2023, 12, 31)),
                (date(2024, 1, 1), date(2024, 12, 31)),
                (date(2025, 1, 1), date(2025, 3, 10)),
            ],
        )

    def test_start_date_after_end_date_is_rejected(self):
        with self.assertRaises(ValueError):
            build_annual_date_ranges(
                "2025-01-01",
                "2024-12-31",
            )

    def test_invalid_date_is_rejected(self):
        with self.assertRaises(ValueError):
            build_annual_date_ranges(
                "2024-13-01",
                "2024-12-31",
            )


class TestNOAAClient(unittest.TestCase):

    def setUp(self):
        self.settings = copy.deepcopy(load_settings())
        self.session = Mock()
        self.sleeper = Mock()

        self.client = NOAAClient(
            settings=self.settings,
            session=self.session,
            sleeper=self.sleeper,
        )

    def test_request_uses_expected_parameters(self):
        self.session.get.return_value = FakeResponse(
            data=[
                {
                    "DATE": "2024-01-01",
                    "STATION": "USW00003820",
                    "TMAX": "12.0",
                    "TMIN": "3.0",
                    "PRCP": "0.0",
                }
            ]
        )

        records = self.client.get_daily_summaries(
            ["USW00003820"],
            "2024-01-01",
            "2024-01-01",
        )

        self.assertEqual(len(records), 1)

        call_args = self.session.get.call_args
        parameters = call_args.kwargs["params"]

        self.assertEqual(
            parameters["dataset"],
            "daily-summaries",
        )
        self.assertEqual(
            parameters["stations"],
            "USW00003820",
        )
        self.assertEqual(
            parameters["dataTypes"],
            "TMAX,TMIN,PRCP",
        )
        self.assertEqual(parameters["units"], "metric")
        self.assertEqual(parameters["format"], "json")
        self.assertEqual(parameters["startDate"], "2024-01-01")
        self.assertEqual(parameters["endDate"], "2024-01-01")

    def test_multiple_years_create_separate_requests(self):
        self.session.get.side_effect = [
            FakeResponse(data=[{"DATE": "2023-12-31"}]),
            FakeResponse(data=[{"DATE": "2024-01-01"}]),
        ]

        records = self.client.get_daily_summaries(
            ["USW00003820"],
            "2023-12-31",
            "2024-01-01",
        )

        self.assertEqual(len(records), 2)
        self.assertEqual(self.session.get.call_count, 2)

    def test_temporary_server_error_is_retried(self):
        self.session.get.side_effect = [
            FakeResponse(status_code=503),
            FakeResponse(data=[{"DATE": "2024-01-01"}]),
        ]

        records = self.client.get_daily_summaries(
            ["USW00003820"],
            "2024-01-01",
            "2024-01-01",
        )

        self.assertEqual(len(records), 1)
        self.assertEqual(self.session.get.call_count, 2)
        self.sleeper.assert_called_once_with(2)

    def test_client_stops_after_maximum_attempts(self):
        self.session.get.return_value = FakeResponse(
            status_code=503
        )

        with self.assertRaises(NOAAAPIError):
            self.client.get_daily_summaries(
                ["USW00003820"],
                "2024-01-01",
                "2024-01-01",
            )

        self.assertEqual(
            self.session.get.call_count,
            self.settings["retrieval"]["max_attempts"],
        )

    def test_client_does_not_retry_bad_request(self):
        self.session.get.return_value = FakeResponse(
            status_code=400
        )

        with self.assertRaises(NOAAAPIError):
            self.client.get_daily_summaries(
                ["USW00003820"],
                "2024-01-01",
                "2024-01-01",
            )

        self.session.get.assert_called_once()

    def test_unexpected_response_structure_is_rejected(self):
        self.session.get.return_value = FakeResponse(
            data={"error": "unexpected response"}
        )

        with self.assertRaises(NOAAAPIError):
            self.client.get_daily_summaries(
                ["USW00003820"],
                "2024-01-01",
                "2024-01-01",
            )

    def test_empty_response_is_allowed(self):
        self.session.get.return_value = FakeResponse(data=[])

        records = self.client.get_daily_summaries(
            ["USW00003820"],
            "2024-01-01",
            "2024-01-01",
        )

        self.assertEqual(records, [])

    def test_duplicate_station_ids_are_removed(self):
        self.session.get.return_value = FakeResponse(data=[])

        self.client.get_daily_summaries(
            ["USW00003820", "USW00003820"],
            "2024-01-01",
            "2024-01-01",
        )

        parameters = self.session.get.call_args.kwargs["params"]

        self.assertEqual(
            parameters["stations"],
            "USW00003820",
        )

    def test_invalid_station_list_is_rejected(self):
        with self.assertRaises(ValueError):
            self.client.get_daily_summaries(
                [],
                "2024-01-01",
                "2024-01-01",
            )
    
    def test_batch_retrieval_continues_after_one_annual_batch_fails(self):
        """Retrieve later annual batches even when one batch fails."""

        self.session.get.side_effect = [
            FakeResponse(
                data=[
                    {"DATE": "2020-01-01", "STATION": "TEST001"}
                ]
            ),
            FakeResponse(status_code=400),
            FakeResponse(
                data=[
                    {"DATE": "2022-01-01", "STATION": "TEST001"}
                ]
            ),
        ]

        result = self.client.get_daily_summaries_with_batch_results(
            ["TEST001"],
            "2020-01-01",
            "2022-12-31",
        )

        self.assertEqual(len(result["records"]), 2)
        self.assertEqual(len(result["successful_batches"]), 2)
        self.assertEqual(len(result["failed_batches"]), 1)
        self.assertTrue(result["is_partial"])
        self.assertEqual(self.session.get.call_count, 3)

    def test_retry_failed_batches_retrieves_only_failed_batches(self):
        """Retry failed annual batches without repeating successful batches."""

        self.session.get.return_value = FakeResponse(
            data=[
                {"DATE": "2021-01-01", "STATION": "TEST001"}
            ]
        )

        failed_batches = [
            {
                "start_date": "2021-01-01",
                "end_date": "2021-12-31",
                "error": "Simulated annual batch failure",
            }
        ]

        result = self.client.retry_failed_batches(
            ["TEST001"],
            failed_batches,
        )

        self.assertEqual(len(result["records"]), 1)
        self.assertEqual(len(result["successful_batches"]), 1)
        self.assertEqual(len(result["failed_batches"]), 0)
        self.assertEqual(self.session.get.call_count, 1)


if __name__ == "__main__":
    unittest.main()
