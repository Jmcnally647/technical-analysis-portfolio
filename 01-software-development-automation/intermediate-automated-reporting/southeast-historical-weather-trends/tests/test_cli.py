
"""Tests for the interactive command-line interface."""

import sys
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src"),
)

from weather_reporting import cli  # type: ignore[import-not-found]


class TestStationSelection(unittest.TestCase):

    def setUp(self):
        self.stations = [
            {
                "city": "Augusta",
                "state": "GA",
                "station_name": "Augusta Regional Airport",
            },
            {
                "city": "Atlanta",
                "state": "GA",
                "station_name": "Atlanta Hartsfield",
            },
        ]

    def test_selects_station_by_number(self):
        result = cli.select_station(
            self.stations,
            input_func=lambda _: "2",
            output_func=lambda _: None,
        )

        self.assertEqual(result, self.stations[1])

    def test_rejects_invalid_and_out_of_range_selections(self):
        responses = iter(["abc", "5", "1"])
        messages = []

        result = cli.select_station(
            self.stations,
            input_func=lambda _: next(responses),
            output_func=messages.append,
        )

        self.assertEqual(result, self.stations[0])
        self.assertTrue(
            any("valid station number" in message for message in messages)
        )
        self.assertTrue(
            any("outside the available station list" in message
                for message in messages)
        )

    def test_empty_station_list_raises_error(self):
        with self.assertRaises(ValueError):
            cli.select_station(
                [],
                input_func=lambda _: "1",
                output_func=lambda _: None,
            )


class TestDateInput(unittest.TestCase):

    def test_accepts_valid_date(self):
        result = cli.prompt_date(
            "Enter date: ",
            input_func=lambda _: "2020-06-15",
            today=date(2020, 12, 31),
            output_func=lambda _: None,
        )

        self.assertEqual(result, date(2020, 6, 15))

    def test_rejects_invalid_and_future_dates(self):
        responses = iter([
            "not-a-date",
            "2021-01-01",
            "2020-06-15",
        ])
        messages = []

        result = cli.prompt_date(
            "Enter date: ",
            input_func=lambda _: next(responses),
            today=date(2020, 12, 31),
            output_func=messages.append,
        )

        self.assertEqual(result, date(2020, 6, 15))
        self.assertTrue(
            any("Invalid date" in message for message in messages)
        )
        self.assertTrue(
            any("Future dates are not permitted" in message
                for message in messages)
        )

    def test_accepts_valid_date_range(self):
        responses = iter(["2020-01-01", "2020-12-31"])

        result = cli.prompt_date_range(
            input_func=lambda _: next(responses),
            today=date(2021, 1, 1),
            output_func=lambda _: None,
        )

        self.assertEqual(
            result,
            (date(2020, 1, 1), date(2020, 12, 31)),
        )

    def test_reprompts_when_start_date_is_after_end_date(self):
        responses = iter([
            "2020-12-31",
            "2020-01-01",
            "2020-01-01",
            "2020-12-31",
        ])
        messages = []

        result = cli.prompt_date_range(
            input_func=lambda _: next(responses),
            today=date(2021, 1, 1),
            output_func=messages.append,
        )

        self.assertEqual(
            result,
            (date(2020, 1, 1), date(2020, 12, 31)),
        )
        self.assertTrue(
            any("Start date cannot be later" in message
                for message in messages)
        )


class TestDuplicatePolicySelection(unittest.TestCase):

    def test_selects_standard_policy(self):
        result = cli.select_duplicate_policy(
            input_func=lambda _: "1",
            output_func=lambda _: None,
        )

        self.assertEqual(result, "standard")

    def test_selects_strict_policy(self):
        result = cli.select_duplicate_policy(
            input_func=lambda _: "2",
            output_func=lambda _: None,
        )

        self.assertEqual(result, "strict")

    def test_cancel_returns_none(self):
        result = cli.select_duplicate_policy(
            input_func=lambda _: "3",
            output_func=lambda _: None,
        )

        self.assertIsNone(result)

    def test_rejects_invalid_policy_selection(self):
        responses = iter(["4", "1"])
        messages = []

        result = cli.select_duplicate_policy(
            input_func=lambda _: next(responses),
            output_func=messages.append,
        )

        self.assertEqual(result, "standard")
        self.assertTrue(
            any("Please enter 1, 2, or 3" in message
                for message in messages)
        )


class TestReportIntervalSelection(unittest.TestCase):

    def test_enter_accepts_all_summary_intervals(self):
        result = cli.select_report_intervals(
            input_func=lambda _: "",
            output_func=lambda _: None,
        )

        self.assertEqual(
            result,
            ["daily", "weekly", "monthly", "annual"],
        )

    def test_selects_requested_intervals(self):
        result = cli.select_report_intervals(
            input_func=lambda _: "1,3",
            output_func=lambda _: None,
        )

        self.assertEqual(
            result,
            ["daily", "weekly", "annual"],
        )

    def test_rejects_invalid_and_duplicate_intervals(self):
        responses = iter(["1,1", "4", "2"])
        messages = []

        result = cli.select_report_intervals(
            input_func=lambda _: next(responses),
            output_func=messages.append,
        )

        self.assertEqual(result, ["daily", "monthly"])
        self.assertEqual(
            sum("Invalid selection" in message for message in messages),
            2,
        )


class TestFailedBatchAction(unittest.TestCase):

    def setUp(self):
        self.failed_batches = [
            {
                "start_date": "2020-01-01",
                "end_date": "2020-12-31",
                "error": "Simulated retrieval failure",
            }
        ]

    def test_selects_retry_action(self):
        result = cli.select_failed_batch_action(
            self.failed_batches,
            input_func=lambda _: "1",
            output_func=lambda _: None,
        )

        self.assertEqual(result, "retry")

    def test_selects_partial_action(self):
        result = cli.select_failed_batch_action(
            self.failed_batches,
            input_func=lambda _: "2",
            output_func=lambda _: None,
        )

        self.assertEqual(result, "partial")

    def test_selects_cancel_action(self):
        result = cli.select_failed_batch_action(
            self.failed_batches,
            input_func=lambda _: "3",
            output_func=lambda _: None,
        )

        self.assertEqual(result, "cancel")

    def test_rejects_invalid_action(self):
        responses = iter(["0", "2"])
        messages = []

        result = cli.select_failed_batch_action(
            self.failed_batches,
            input_func=lambda _: next(responses),
            output_func=messages.append,
        )

        self.assertEqual(result, "partial")
        self.assertTrue(
            any("Please enter 1, 2, or 3" in message
                for message in messages)
        )


class TestOverwriteConfirmation(unittest.TestCase):

    def test_nonexistent_file_does_not_require_confirmation(self):
        with TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "report.xlsx"

            result = cli.confirm_overwrite(
                output_path,
                input_func=lambda _: self.fail(
                    "Input should not be requested."
                ),
            )

        self.assertTrue(result)

    def test_user_can_confirm_overwrite(self):
        with TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "report.xlsx"
            output_path.touch()

            result = cli.confirm_overwrite(
                output_path,
                input_func=lambda _: "y",
            )

        self.assertTrue(result)

    def test_user_can_decline_overwrite(self):
        with TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "report.xlsx"
            output_path.touch()

            result = cli.confirm_overwrite(
                output_path,
                input_func=lambda _: "n",
            )

        self.assertFalse(result)

    def test_reprompts_after_invalid_overwrite_response(self):
        with TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "report.xlsx"
            output_path.touch()

            responses = iter(["maybe", "yes"])
            messages = []

            result = cli.confirm_overwrite(
                output_path,
                input_func=lambda _: next(responses),
                output_func=messages.append,
            )

        self.assertTrue(result)
        self.assertTrue(
            any("Please enter y or n" in message
                for message in messages)
        )


class TestDisplayFunctions(unittest.TestCase):

    def test_display_progress_outputs_message(self):
        messages = []

        cli.display_progress(
            "Retrieving weather observations...",
            output_func=messages.append,
        )

        self.assertIn(
            "\nRetrieving weather observations...",
            messages,
        )

    def test_display_run_result_includes_status_and_output_path(self):
        messages = []

        cli.display_run_result(
            "Success",
            output_path="output/weather_report.xlsx",
            output_func=messages.append,
        )

        self.assertIn("Status: Success", messages)
        self.assertIn("Output: output/weather_report.xlsx", messages)

    def test_display_run_result_without_output_path(self):
        messages = []

        cli.display_run_result(
            "Run cancelled",
            output_func=messages.append,
        )

        self.assertIn("Status: Run cancelled", messages)
        self.assertFalse(
            any(message.startswith("Output:") for message in messages)
        )


if __name__ == "__main__":
    unittest.main()
