
"""Tests for Excel weather report generation."""

import unittest
import tempfile

from datetime import date
from pathlib import Path

from openpyxl import load_workbook

from src.weather_reporting.excel_report import (
    generate_excel_report,
)


class TestExcelReport(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.output_path = (
            Path(self.temp_directory.name) / "weather_report.xlsx"
        )

        self.metadata = {
            "station_name": "Augusta Regional Airport",
            "station_id": "USW00003820",
            "start_date": "2026-06-01",
            "end_date": "2026-06-02",
        }

        self.daily_records = [
            {
                "date": date(2026, 6, 1),
                "station_id": "USW00003820",
                "tmax_c": 30.0,
                "tmax_eligible": True,
                "tmin_c": 18.0,
                "tmin_eligible": True,
                "prcp_mm": 5.0,
                "prcp_eligible": True,
                "prcp_is_trace": False,
                "coverage": {
                    "TMAX": {"coverage_pct": 100.0},
                    "TMIN": {"coverage_pct": 100.0},
                    "PRCP": {"coverage_pct": 100.0},
                },
            },
            {
                "date": date(2026, 6, 2),
                "station_id": "USW00003820",
                "tmax_c": 32.0,
                "tmax_eligible": True,
                "tmin_c": 19.0,
                "tmin_eligible": True,
                "prcp_mm": 0.0,
                "prcp_eligible": True,
                "prcp_is_trace": False,
                "coverage": {
                    "TMAX": {"coverage_pct": 100.0},
                    "TMIN": {"coverage_pct": 100.0},
                    "PRCP": {"coverage_pct": 100.0},
                },
            },
        ]

        self.summary_records = [
            {
                "period_label": "2026-W23",
                "period_start": date(2026, 6, 1),
                "period_end": date(2026, 6, 2),
                "station_id": "USW00003820",
                "tmax_avg_c": 31.0,
                "tmax_high_c": 32.0,
                "tmin_avg_c": 18.5,
                "tmin_low_c": 18.0,
                "prcp_total_mm": 5.0,
                "trace_prcp_count": 0,
                "coverage": {
                    "TMAX": {
                        "expected_days": 2,
                        "eligible_observations": 2,
                        "missing_or_ineligible": 0,
                        "coverage_pct": 100.0,
                    },
                    "TMIN": {
                        "expected_days": 2,
                        "eligible_observations": 2,
                        "missing_or_ineligible": 0,
                        "coverage_pct": 100.0,
                    },
                    "PRCP": {
                        "expected_days": 2,
                        "eligible_observations": 2,
                        "missing_or_ineligible": 0,
                        "coverage_pct": 100.0,
                    },
                },
            }
        ]

    def tearDown(self):
        self.temp_directory.cleanup()

    def generate_report(self, issues=None):
        return generate_excel_report(
            output_path=self.output_path,
            report_metadata=self.metadata,
            daily_records=self.daily_records,
            weekly_summaries=self.summary_records,
            monthly_summaries=self.summary_records,
            annual_summaries=self.summary_records,
            issues=issues,
        )

    def test_workbook_is_created(self):
        self.generate_report()

        self.assertTrue(self.output_path.exists())

    def test_all_six_worksheets_are_created(self):
        self.generate_report()

        workbook = load_workbook(self.output_path)

        expected_sheets = [
            "Overview",
            "Daily Data",
            "Weekly Summary",
            "Monthly Summary",
            "Annual Summary",
            "Exceptions & Data Quality",
        ]

        self.assertEqual(workbook.sheetnames, expected_sheets)

        workbook.close()

    def test_daily_data_is_written_correctly(self):
        self.generate_report()

        workbook = load_workbook(self.output_path)
        worksheet = workbook["Daily Data"]

        self.assertEqual(worksheet.max_row, 3)
        self.assertEqual(worksheet["A2"].value.date(), date(2026, 6, 1))
        self.assertEqual(worksheet["C2"].value, 30.0)
        self.assertEqual(worksheet["G2"].value, 5.0)

        workbook.close()

    def test_summary_data_is_written_correctly(self):
        self.generate_report()

        workbook = load_workbook(self.output_path)
        worksheet = workbook["Weekly Summary"]

        self.assertEqual(worksheet["A2"].value, "2026-W23")
        self.assertEqual(worksheet["E2"].value, 31.0)
        self.assertEqual(worksheet["I2"].value, 5.0)
        self.assertEqual(worksheet["K2"].value, 1.0)

        workbook.close()

    def test_successful_execution_is_reported_when_no_issues_exist(self):
        self.generate_report()

        workbook = load_workbook(self.output_path)
        worksheet = workbook["Exceptions & Data Quality"]

        self.assertIn(
            "No issues detected",
            worksheet["F2"].value,
        )

        self.assertEqual(worksheet["E2"].value, "Success")

        overview = workbook["Overview"]

        self.assertEqual(
            overview["B8"].value,
            "Completed successfully",
        )

        workbook.close()

    def test_exceptions_are_written_to_worksheet(self):
        issues = [
            {
                "date": date(2026, 6, 2),
                "station_id": "USW00003820",
                "category": "Missing Observation",
                "measurement": "TMAX",
                "severity": "Warning",
                "description": "Maximum temperature unavailable.",
                "action_taken": "Excluded from calculations.",
                "impact": "Reduced TMAX coverage.",
            }
        ]

        self.generate_report(issues=issues)

        workbook = load_workbook(self.output_path)
        worksheet = workbook["Exceptions & Data Quality"]

        self.assertEqual(
            worksheet["C2"].value,
            "Missing Observation",
        )
        self.assertEqual(worksheet["E2"].value, "Warning")
        self.assertEqual(
            worksheet["F2"].value,
            "Maximum temperature unavailable.",
        )

        overview = workbook["Overview"]

        self.assertEqual(
            overview["B8"].value,
            "Completed with warnings",
        )
        self.assertEqual(overview["B12"].value, 1)

        workbook.close()

    def test_excel_tables_are_created(self):
        self.generate_report()

        workbook = load_workbook(self.output_path)

        self.assertIn(
            "DailyWeatherData",
            workbook["Daily Data"].tables,
        )

        self.assertIn(
            "WeeklyWeatherSummary",
            workbook["Weekly Summary"].tables,
        )

        self.assertIn(
            "DataQualityIssues",
            workbook["Exceptions & Data Quality"].tables,
        )

        workbook.close()


if __name__ == "__main__":
    unittest.main()
