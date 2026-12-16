
"""Integration tests for the main weather reporting workflow."""

import sys
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src"),
)

from weather_reporting import main as main_module  # pyright: ignore[reportMissingImports]


class TestMainHelpers(unittest.TestCase):

    def test_output_filename_contains_run_details(self):
        with TemporaryDirectory() as temporary_directory:
            output_directory = Path(temporary_directory)

            output_path = main_module._build_output_path(
                output_directory,
                "USW00003820",
                date(2020, 1, 1),
                date(2020, 12, 31),
                "abc123",
            )

            self.assertEqual(
                output_path.name,
                "weather_trends_USW00003820_"
                "2020-01-01_2020-12-31_abc123.xlsx",
            )

    def test_relative_paths_resolve_from_project_root(self):
        result = main_module._resolve_project_path("output")

        self.assertEqual(
            result,
            main_module.PROJECT_ROOT / "output",
        )

    def test_absolute_paths_remain_absolute(self):
        absolute_path = Path("C:/weather/output")

        result = main_module._resolve_project_path(
            absolute_path
        )

        self.assertEqual(result, absolute_path)


class TestIssueCollection(unittest.TestCase):

    def test_measurement_issues_are_collected(self):
        observations = [
            {
                "station_id": "USW00003820",
                "date": date(2020, 1, 1),
                "validation": {
                    "record_issues": [],
                    "measurements": {
                        "TMAX": {
                            "is_valid": True,
                            "eligible": False,
                            "issues": ["Measurement is missing."],
                        },
                    },
                },
            }
        ]

        issues = main_module._collect_issues(observations)

        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0]["measurement"], "TMAX")
        self.assertEqual(issues[0]["severity"], "warning")

    def test_duplicate_issue_descriptions_are_not_repeated(self):
        observations = [
            {
                "station_id": "USW00003820",
                "date": date(2020, 1, 1),
                "validation": {
                    "record_issues": [],
                    "measurements": {
                        "TMAX": {
                            "is_valid": True,
                            "eligible": False,
                            "issues": ["Measurement is missing."],
                        },
                    },
                },
            },
            {
                "station_id": "USW00003820",
                "date": date(2020, 1, 1),
                "validation": {
                    "record_issues": [],
                    "measurements": {
                        "TMAX": {
                            "is_valid": True,
                            "eligible": False,
                            "issues": ["Measurement is missing."],
                        },
                    },
                },
            },
        ]

        issues = main_module._collect_issues(observations)

        self.assertEqual(len(issues), 1)

    def test_unavailable_attributes_are_informational(self):
        observations = [
            {
                "station_id": "USW00003820",
                "date": date(2020, 1, 1),
                "validation": {
                    "record_issues": [],
                    "measurements": {
                        "TMAX": {
                            "is_valid": True,
                            "eligible": True,
                            "issues": [
                                "Measurement attributes unavailable."
                            ],
                        },
                    },
                },
            }
        ]

        issues = main_module._collect_issues(observations)

        self.assertEqual(issues[0]["severity"], "info")


class TestApplicationCancellation(unittest.TestCase):

    @patch.object(main_module, "load_settings")
    @patch.object(main_module, "configure_logger")
    @patch.object(main_module, "load_stations")
    @patch.object(main_module, "select_station")
    @patch.object(main_module, "prompt_date_range")
    @patch.object(main_module, "select_duplicate_policy")
    @patch.object(main_module, "display_run_result")
    def test_duplicate_policy_cancellation_stops_workflow(
        self,
        mock_display_result,
        mock_duplicate_policy,
        mock_date_range,
        mock_station,
        mock_load_stations,
        mock_logger,
        mock_settings,
    ):
        mock_settings.return_value = {
            "paths": {
                "log_directory": "logs",
            }
        }

        mock_station.return_value = {
            "station_id": "USW00003820",
            "station_name": "Augusta Bush Field Airport",
        }

        mock_date_range.return_value = (
            date(2020, 1, 1),
            date(2020, 12, 31),
        )
        
        mock_duplicate_policy.return_value = None

        result = main_module.run_application()

        self.assertEqual(result, 0)
        mock_display_result.assert_called_once_with(
            "Run cancelled"
        )

        mock_date_range.assert_called_once()
        mock_load_stations.assert_called_once()

        mock_settings.assert_called_once()


class TestSuccessfulApplication(unittest.TestCase):

    def test_successful_run_generates_excel_report(self):
        start_date = date(2020, 1, 1)
        end_date = date(2020, 12, 31)

        settings = {
            "paths": {
                "log_directory": "logs",
                "output_directory": "output",
            },
            "noaa": {
                "dataset": "daily-summaries",
            },
        }

        station = {
            "station_id": "USW00003820",
            "station_name": "Augusta Bush Field Airport",
        }

        raw_records = [{"source": "mock NOAA record"}]
        normalized_records = [{"normalized": True}]
        validated_records = [{"validated": True}]
        processed_records = [{"processed": True}]
        daily_records = [{"daily": True}]

        with patch.object(
            main_module, "load_settings", return_value=settings
        ), patch.object(
            main_module, "configure_logger"
        ) as mock_configure_logger, patch.object(
            main_module, "load_stations", return_value=[station]
        ), patch.object(
            main_module, "select_station", return_value=station
        ), patch.object(
            main_module,
            "prompt_date_range",
            return_value=(start_date, end_date),
        ), patch.object(
            main_module, "select_duplicate_policy", return_value="standard"
        ), patch.object(
            main_module,
            "select_report_intervals",
            return_value=["weekly", "monthly", "annual"],
        ), patch.object(
            main_module, "NOAAClient"
        ) as mock_noaa_client, patch.object(
            main_module,
            "normalize_records",
            return_value=normalized_records,
        ) as mock_normalize, patch.object(
            main_module,
            "validate_observations",
            return_value=validated_records,
        ) as mock_validate, patch.object(
            main_module, "process_duplicates"
        ) as mock_duplicates, patch.object(
            main_module,
            "calculate_daily_summaries",
            return_value=daily_records,
        ) as mock_calculate, patch.object(
            main_module,
            "aggregate_reporting_periods",
            return_value=[],
        ) as mock_aggregate, patch.object(
            main_module, "confirm_overwrite", return_value=True
        ), patch.object(
            main_module, "generate_excel_report"
        ) as mock_generate_report, patch.object(
            main_module, "display_run_result"
        ) as mock_display_result:

            mock_noaa_client.return_value.get_daily_summaries_with_batch_results.return_value = {
                "records": raw_records,
                "successful_batches": [
                    {
                        "start_date": "2020-01-01",
                        "end_date": "2020-12-31",
                        "record_count": 1,
                    }
                ],
                "failed_batches": [],
                "is_partial": False,
            }

            mock_duplicates.return_value = {
                "observations": processed_records,
                "duplicate_groups": [],
                "actions": [],
                "summary": {},
            }

            mock_generate_report.return_value = (
                main_module.PROJECT_ROOT / "output" / "test_report.xlsx"
            )

            mock_logger = mock_configure_logger.return_value

            result = main_module.run_application()

        self.assertEqual(result, 0)

        mock_noaa_client.return_value.get_daily_summaries_with_batch_results.assert_called_once_with(
            ["USW00003820"],
            start_date,
            end_date,
        )

        mock_normalize.assert_called_once_with(raw_records)

        mock_validate.assert_called_once()

        mock_duplicates.assert_called_once_with(
            validated_records,
            policy="standard",
        )

        mock_calculate.assert_called_once_with(
            processed_records,
            start_date,
            end_date,
            "USW00003820",
        )

        self.assertEqual(mock_aggregate.call_count, 3)

        mock_generate_report.assert_called_once()
        mock_display_result.assert_called_once()

        self.assertTrue(mock_logger.info.called)


    def test_failed_batch_retry_recovers_and_generates_report(self):
        start_date = date(2020, 1, 1)
        end_date = date(2021, 12, 31)

        settings = {
            "paths": {
                "log_directory": "logs",
                "output_directory": "output",
            },
            "noaa": {
                "dataset": "daily-summaries",
            },
        }

        station = {
            "station_id": "USW00003820",
            "station_name": "Augusta Bush Field Airport",
        }

        initial_records = [{"source": "2020 NOAA record"}]
        retry_records = [{"source": "2021 NOAA record"}]
        all_raw_records = initial_records + retry_records

        normalized_records = [{"normalized": True}]
        validated_records = [{"validated": True}]
        processed_records = [{"processed": True}]
        daily_records = [{"daily": True}]

        failed_batches = [
            {
                "start_date": "2021-01-01",
                "end_date": "2021-12-31",
                "error": "Simulated temporary NOAA failure.",
            }
        ]

        retry_result = {
            "records": retry_records,
            "successful_batches": [
                {
                    "start_date": "2021-01-01",
                    "end_date": "2021-12-31",
                    "record_count": 1,
                }
            ],
            "failed_batches": [],
        }

        with patch.object(
            main_module, "load_settings", return_value=settings
        ), patch.object(
            main_module, "configure_logger"
        ), patch.object(
            main_module, "load_stations", return_value=[station]
        ), patch.object(
            main_module, "select_station", return_value=station
        ), patch.object(
            main_module,
            "prompt_date_range",
            return_value=(start_date, end_date),
        ), patch.object(
            main_module, "select_duplicate_policy", return_value="standard"
        ), patch.object(
            main_module,
            "select_report_intervals",
            return_value=["weekly", "monthly", "annual"],
        ), patch.object(
            main_module, "NOAAClient"
        ) as mock_noaa_client, patch.object(
            main_module,
            "select_failed_batch_action",
            return_value="retry",
        ) as mock_select_action, patch.object(
            main_module,
            "normalize_records",
            return_value=normalized_records,
        ) as mock_normalize, patch.object(
            main_module,
            "validate_observations",
            return_value=validated_records,
        ), patch.object(
            main_module, "process_duplicates"
        ) as mock_duplicates, patch.object(
            main_module,
            "calculate_daily_summaries",
            return_value=daily_records,
        ), patch.object(
            main_module,
            "aggregate_reporting_periods",
            return_value=[],
        ), patch.object(
            main_module, "confirm_overwrite", return_value=True
        ), patch.object(
            main_module, "generate_excel_report"
        ) as mock_generate_report, patch.object(
            main_module, "display_run_result"
        ):

            mock_noaa_client.return_value.get_daily_summaries_with_batch_results.return_value = {
                "records": initial_records,
                "successful_batches": [
                    {
                        "start_date": "2020-01-01",
                        "end_date": "2020-12-31",
                        "record_count": 1,
                    }
                ],
                "failed_batches": failed_batches,
                "is_partial": True,
            }

            mock_noaa_client.return_value.retry_failed_batches.return_value = (
                retry_result
            )

            mock_duplicates.return_value = {
                "observations": processed_records,
                "duplicate_groups": [],
                "actions": [],
                "summary": {},
            }

            mock_generate_report.return_value = (
                main_module.PROJECT_ROOT / "output" / "test_report.xlsx"
            )

            result = main_module.run_application()

        self.assertEqual(result, 0)

        mock_select_action.assert_called_once_with(failed_batches)

        mock_noaa_client.return_value.retry_failed_batches.assert_called_once_with(
            ["USW00003820"],
            failed_batches,
        )

        mock_normalize.assert_called_once_with(all_raw_records)

        mock_generate_report.assert_called_once()


    def test_partial_data_choice_generates_report_with_warning(self):
        start_date = date(2020, 1, 1)
        end_date = date(2021, 12, 31)

        settings = {
            "paths": {
                "log_directory": "logs",
                "output_directory": "output",
            },
            "noaa": {
                "dataset": "daily-summaries",
            },
        }

        station = {
            "station_id": "USW00003820",
            "station_name": "Augusta Bush Field Airport",
        }

        raw_records = [{"source": "2020 NOAA record"}]
        normalized_records = [{"normalized": True}]
        validated_records = [{"validated": True}]
        processed_records = [{"processed": True}]
        daily_records = [{"daily": True}]

        failed_batches = [
            {
                "start_date": "2021-01-01",
                "end_date": "2021-12-31",
                "error": "Simulated NOAA service outage.",
            }
        ]

        with patch.object(
            main_module, "load_settings", return_value=settings
        ), patch.object(
            main_module, "configure_logger"
        ), patch.object(
            main_module, "load_stations", return_value=[station]
        ), patch.object(
            main_module, "select_station", return_value=station
        ), patch.object(
            main_module,
            "prompt_date_range",
            return_value=(start_date, end_date),
        ), patch.object(
            main_module, "select_duplicate_policy", return_value="standard"
        ), patch.object(
            main_module,
            "select_report_intervals",
            return_value=["weekly", "monthly", "annual"],
        ), patch.object(
            main_module, "NOAAClient"
        ) as mock_noaa_client, patch.object(
            main_module,
            "select_failed_batch_action",
            return_value="partial",
        ) as mock_select_action, patch.object(
            main_module,
            "normalize_records",
            return_value=normalized_records,
        ), patch.object(
            main_module,
            "validate_observations",
            return_value=validated_records,
        ), patch.object(
            main_module, "process_duplicates"
        ) as mock_duplicates, patch.object(
            main_module,
            "calculate_daily_summaries",
            return_value=daily_records,
        ), patch.object(
            main_module,
            "aggregate_reporting_periods",
            return_value=[],
        ), patch.object(
            main_module, "confirm_overwrite", return_value=True
        ), patch.object(
            main_module, "generate_excel_report"
        ) as mock_generate_report, patch.object(
            main_module, "display_run_result"
        ):

            mock_noaa_client.return_value.get_daily_summaries_with_batch_results.return_value = {
                "records": raw_records,
                "successful_batches": [
                    {
                        "start_date": "2020-01-01",
                        "end_date": "2020-12-31",
                        "record_count": 1,
                    }
                ],
                "failed_batches": failed_batches,
                "is_partial": True,
            }

            mock_duplicates.return_value = {
                "observations": processed_records,
                "duplicate_groups": [],
                "actions": [],
                "summary": {},
            }

            mock_generate_report.return_value = (
                main_module.PROJECT_ROOT / "output" / "test_report.xlsx"
            )

            result = main_module.run_application()

        self.assertEqual(result, 0)

        mock_select_action.assert_called_once_with(failed_batches)

        mock_noaa_client.return_value.retry_failed_batches.assert_not_called()

        mock_generate_report.assert_called_once()

        report_metadata = mock_generate_report.call_args.kwargs["report_metadata"]

        self.assertEqual(report_metadata["status"], "Partial Success")

        report_issues = mock_generate_report.call_args.kwargs["issues"]

        self.assertTrue(
            any(
                issue["category"] == "Data Retrieval"
                and issue["severity"] == "warning"
                for issue in report_issues
            )
        )


    def test_failed_batch_cancellation_stops_report_generation(self):
        start_date = date(2020, 1, 1)
        end_date = date(2021, 12, 31)

        settings = {
            "paths": {
                "log_directory": "logs",
                "output_directory": "output",
            },
            "noaa": {
                "dataset": "daily-summaries",
            },
        }

        station = {
            "station_id": "USW00003820",
            "station_name": "Augusta Bush Field Airport",
        }

        failed_batches = [
            {
                "start_date": "2020-01-01",
                "end_date": "2020-12-31",
                "error": "Simulated NOAA service outage.",
            },
            {
                "start_date": "2021-01-01",
                "end_date": "2021-12-31",
                "error": "Simulated NOAA service outage.",
            },
        ]

        with patch.object(
            main_module, "load_settings", return_value=settings
        ), patch.object(
            main_module, "configure_logger"
        ) as mock_configure_logger, patch.object(
            main_module, "load_stations", return_value=[station]
        ), patch.object(
            main_module, "select_station", return_value=station
        ), patch.object(
            main_module,
            "prompt_date_range",
            return_value=(start_date, end_date),
        ), patch.object(
            main_module, "select_duplicate_policy", return_value="standard"
        ), patch.object(
            main_module,
            "select_report_intervals",
            return_value=["weekly", "monthly", "annual"],
        ), patch.object(
            main_module, "NOAAClient"
        ) as mock_noaa_client, patch.object(
            main_module,
            "select_failed_batch_action",
            return_value="cancel",
        ) as mock_select_action, patch.object(
            main_module, "generate_excel_report"
        ) as mock_generate_report, patch.object(
            main_module, "display_run_result"
        ) as mock_display_result:

            mock_noaa_client.return_value.get_daily_summaries_with_batch_results.return_value = {
                "records": [],
                "successful_batches": [],
                "failed_batches": failed_batches,
                "is_partial": False,
            }

            result = main_module.run_application()

        self.assertEqual(result, 0)

        mock_select_action.assert_called_once_with(failed_batches)

        mock_noaa_client.return_value.retry_failed_batches.assert_not_called()

        mock_generate_report.assert_not_called()

        mock_display_result.assert_called_once_with("Run cancelled")


class TestNOAAFailureHandling(unittest.TestCase):

    def test_noaa_failure_stops_report_generation(self):
        settings = {
            "paths": {
                "log_directory": "logs",
                "output_directory": "output",
            },
            "noaa": {
                "dataset": "daily-summaries",
            },
        }

        station = {
            "station_id": "USW00003820",
            "station_name": "Augusta Bush Field Airport",
        }

        with patch.object(
            main_module, "load_settings", return_value=settings
        ), patch.object(
            main_module, "configure_logger"
        ) as mock_configure_logger, patch.object(
            main_module, "load_stations", return_value=[station]
        ), patch.object(
            main_module, "select_station", return_value=station
        ), patch.object(
            main_module,
            "prompt_date_range",
            return_value=(date(2020, 1, 1), date(2020, 12, 31)),
        ), patch.object(
            main_module, "select_duplicate_policy", return_value="standard"
        ), patch.object(
            main_module, "select_report_intervals",
            return_value=["weekly", "monthly", "annual"],
        ), patch.object(
            main_module, "NOAAClient"
        ) as mock_noaa_client, patch.object(
            main_module, "generate_excel_report"
        ) as mock_generate_report, patch.object(
            main_module, "display_run_result"
        ) as mock_display_result:

            mock_noaa_client.return_value.get_daily_summaries_with_batch_results.side_effect = (
                main_module.NOAAAPIError("Simulated NOAA service outage.")
            )

            result = main_module.run_application()

        self.assertEqual(result, 1)

        mock_display_result.assert_called_once_with(
            "Retrieval Failure"
        )

        mock_generate_report.assert_not_called()

        mock_configure_logger.return_value.exception.assert_called_once()


if __name__ == "__main__":
    unittest.main()

