
"""Tests for daily weather calculations and coverage."""

import unittest
from datetime import date

from src.weather_reporting.calculations import (
    CalculationError,
    aggregate_reporting_periods,
    calculate_daily_summaries,
)


STATION_ID = "USW00003820"


def make_observation(
    observation_date,
    tmax=20.0,
    tmin=10.0,
    prcp=5.0,
    eligible_tmax=True,
    eligible_tmin=True,
    eligible_prcp=True,
    is_trace=False,
):
    """Create a synthetic validated observation."""

    return {
        "station_id": STATION_ID,
        "date": observation_date,
        "tmax_c": tmax,
        "tmin_c": tmin,
        "prcp_mm": prcp,
        "prcp_is_trace": is_trace,
        "validation": {
            "measurements": {
                "TMAX": {"eligible": eligible_tmax},
                "TMIN": {"eligible": eligible_tmin},
                "PRCP": {"eligible": eligible_prcp},
            }
        },
    }


class TestDailyCalculations(unittest.TestCase):

    def calculate(self, observations, start, end):
        return calculate_daily_summaries(
            observations,
            start,
            end,
            STATION_ID,
        )

    def test_complete_daily_observation(self):
        observations = [
            make_observation(date(2024, 1, 1))
        ]

        result = self.calculate(
            observations,
            date(2024, 1, 1),
            date(2024, 1, 1),
        )

        daily = result[0]

        self.assertEqual(daily["tmax_c"], 20.0)
        self.assertEqual(daily["tmin_c"], 10.0)
        self.assertEqual(daily["prcp_mm"], 5.0)

        self.assertEqual(
            daily["coverage"]["TMAX"]["coverage_pct"],
            100.0,
        )

    def test_missing_tmax_does_not_exclude_other_measurements(self):
        observations = [
            make_observation(
                date(2024, 1, 1),
                tmax=None,
                eligible_tmax=False,
            )
        ]

        daily = self.calculate(
            observations,
            date(2024, 1, 1),
            date(2024, 1, 1),
        )[0]

        self.assertIsNone(daily["tmax_c"])
        self.assertEqual(daily["tmin_c"], 10.0)
        self.assertEqual(daily["prcp_mm"], 5.0)

        self.assertEqual(
            daily["coverage"]["TMAX"]["coverage_pct"],
            0.0,
        )

        self.assertEqual(
            daily["coverage"]["TMIN"]["coverage_pct"],
            100.0,
        )

    def test_missing_tmin_does_not_exclude_other_measurements(self):
        observations = [
            make_observation(
                date(2024, 1, 1),
                tmin=None,
                eligible_tmin=False,
            )
        ]

        daily = self.calculate(
            observations,
            date(2024, 1, 1),
            date(2024, 1, 1),
        )[0]

        self.assertEqual(daily["tmax_c"], 20.0)
        self.assertIsNone(daily["tmin_c"])
        self.assertEqual(daily["prcp_mm"], 5.0)

    def test_missing_precipitation_does_not_exclude_temperatures(self):
        observations = [
            make_observation(
                date(2024, 1, 1),
                prcp=None,
                eligible_prcp=False,
            )
        ]

        daily = self.calculate(
            observations,
            date(2024, 1, 1),
            date(2024, 1, 1),
        )[0]

        self.assertEqual(daily["tmax_c"], 20.0)
        self.assertEqual(daily["tmin_c"], 10.0)
        self.assertIsNone(daily["prcp_mm"])

    def test_quality_excluded_measurement_is_not_calculated(self):
        observations = [
            make_observation(
                date(2024, 1, 1),
                tmax=25.0,
                eligible_tmax=False,
            )
        ]

        daily = self.calculate(
            observations,
            date(2024, 1, 1),
            date(2024, 1, 1),
        )[0]

        self.assertIsNone(daily["tmax_c"])
        self.assertFalse(daily["tmax_eligible"])

    def test_trace_precipitation_is_counted_separately(self):
        observations = [
            make_observation(
                date(2024, 1, 1),
                prcp=0.0,
                is_trace=True,
            )
        ]

        daily = self.calculate(
            observations,
            date(2024, 1, 1),
            date(2024, 1, 1),
        )[0]

        self.assertEqual(daily["prcp_mm"], 0.0)
        self.assertTrue(daily["prcp_is_trace"])
        self.assertEqual(daily["trace_prcp_count"], 1)

    def test_missing_calendar_date_is_included(self):
        observations = [
            make_observation(date(2024, 1, 1)),
            make_observation(date(2024, 1, 3)),
        ]

        result = self.calculate(
            observations,
            date(2024, 1, 1),
            date(2024, 1, 3),
        )

        self.assertEqual(len(result), 3)
        self.assertEqual(result[1]["date"], date(2024, 1, 2))
        self.assertIsNone(result[1]["tmax_c"])
        self.assertEqual(
            result[1]["coverage"]["TMAX"]["missing_or_ineligible"],
            1,
        )

    def test_empty_observations_still_produce_expected_dates(self):
        result = self.calculate(
            [],
            date(2024, 1, 1),
            date(2024, 1, 3),
        )

        self.assertEqual(len(result), 3)

        for daily in result:
            self.assertEqual(
                daily["coverage"]["TMAX"]["coverage_pct"],
                0.0,
            )

    def test_observations_outside_requested_range_are_ignored(self):
        observations = [
            make_observation(date(2023, 12, 31)),
            make_observation(date(2024, 1, 1)),
            make_observation(date(2024, 1, 2)),
        ]

        result = self.calculate(
            observations,
            date(2024, 1, 1),
            date(2024, 1, 1),
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["date"], date(2024, 1, 1))

    def test_leap_day_is_included(self):
        result = self.calculate(
            [],
            date(2024, 2, 28),
            date(2024, 3, 1),
        )

        self.assertEqual(len(result), 3)
        self.assertEqual(result[1]["date"], date(2024, 2, 29))

    def test_identical_eligible_values_do_not_inflate_coverage(self):
        observation = make_observation(date(2024, 1, 1))

        result = self.calculate(
            [observation, observation.copy()],
            date(2024, 1, 1),
            date(2024, 1, 1),
        )

        daily = result[0]

        self.assertEqual(
            daily["coverage"]["TMAX"]["eligible_observations"],
            1,
        )

    def test_conflicting_eligible_values_raise_error(self):
        observations = [
            make_observation(date(2024, 1, 1), tmax=20.0),
            make_observation(date(2024, 1, 1), tmax=25.0),
        ]

        with self.assertRaises(CalculationError):
            self.calculate(
                observations,
                date(2024, 1, 1),
                date(2024, 1, 1),
            )

    def test_station_mismatch_raises_error(self):
        observation = make_observation(date(2024, 1, 1))
        observation["station_id"] = "DIFFERENT_STATION"

        with self.assertRaises(CalculationError):
            self.calculate(
                [observation],
                date(2024, 1, 1),
                date(2024, 1, 1),
            )

    def test_invalid_date_range_raises_error(self):
        with self.assertRaises(CalculationError):
            self.calculate(
                [],
                date(2024, 1, 2),
                date(2024, 1, 1),
            )

    def test_daily_results_do_not_create_mean_temperature(self):
        observations = [
            make_observation(date(2024, 1, 1))
        ]

        daily = self.calculate(
            observations,
            date(2024, 1, 1),
            date(2024, 1, 1),
        )[0]

        self.assertNotIn("mean_temperature", daily)
        self.assertNotIn("daily_mean_c", daily)


if __name__ == "__main__":
    unittest.main()

 
class TestReportingPeriodAggregation(unittest.TestCase):

    def make_daily_records(self, observations, start, end):
        return calculate_daily_summaries(
            observations,
            start,
            end,
            STATION_ID,
        )

    def aggregate(self, daily_records, interval, start, end):
        return aggregate_reporting_periods(
            daily_records,
            interval,
            start,
            end,
        )

    def test_weekly_aggregation_uses_monday_through_sunday(self):
        observations = [
            make_observation(date(2026, 6, 1), tmax=20, tmin=10, prcp=2),
            make_observation(date(2026, 6, 2), tmax=22, tmin=12, prcp=3),
            make_observation(date(2026, 6, 3), tmax=24, tmin=14, prcp=4),
            make_observation(date(2026, 6, 4), tmax=26, tmin=16, prcp=5),
            make_observation(date(2026, 6, 5), tmax=28, tmin=18, prcp=6),
            make_observation(date(2026, 6, 6), tmax=30, tmin=20, prcp=7),
            make_observation(date(2026, 6, 7), tmax=32, tmin=22, prcp=8),
        ]

        daily = self.make_daily_records(
            observations, date(2026, 6, 1), date(2026, 6, 7)
        )
        result = self.aggregate(
            daily, "weekly", date(2026, 6, 1), date(2026, 6, 7)
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["period_start"], date(2026, 6, 1))
        self.assertEqual(result[0]["period_end"], date(2026, 6, 7))
        self.assertEqual(result[0]["tmax_avg_c"], 26.0)
        self.assertEqual(result[0]["tmin_avg_c"], 16.0)
        self.assertEqual(result[0]["tmax_high_c"], 32.0)
        self.assertEqual(result[0]["tmin_low_c"], 10.0)
        self.assertEqual(result[0]["prcp_total_mm"], 35.0)

    def test_partial_first_week_uses_only_requested_dates(self):
        observations = [
            make_observation(date(2026, 6, 3)),
            make_observation(date(2026, 6, 4)),
        ]

        daily = self.make_daily_records(
            observations, date(2026, 6, 3), date(2026, 6, 4)
        )
        result = self.aggregate(
            daily, "weekly", date(2026, 6, 3), date(2026, 6, 4)
        )

        coverage = result[0]["coverage"]["TMAX"]

        self.assertEqual(coverage["expected_days"], 2)
        self.assertEqual(coverage["eligible_observations"], 2)
        self.assertEqual(coverage["coverage_pct"], 100.0)

    def test_partial_first_and_last_weeks_create_separate_periods(self):
        daily = self.make_daily_records(
            [],
            date(2026, 6, 5),
            date(2026, 6, 9),
        )
        result = self.aggregate(
            daily, "weekly", date(2026, 6, 5), date(2026, 6, 9)
        )

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["coverage"]["TMAX"]["expected_days"], 3)
        self.assertEqual(result[1]["coverage"]["TMAX"]["expected_days"], 2)

    def test_week_crossing_year_boundary_stays_one_week(self):
        daily = self.make_daily_records(
            [],
            date(2026, 12, 28),
            date(2027, 1, 3),
        )
        result = self.aggregate(
            daily, "weekly", date(2026, 12, 28), date(2027, 1, 3)
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["period_label"], "2026-W53")
        self.assertEqual(result[0]["coverage"]["TMAX"]["expected_days"], 7)

    def test_monthly_aggregation_groups_calendar_months(self):
        daily = self.make_daily_records(
            [
                make_observation(date(2026, 1, 1), tmax=10),
                make_observation(date(2026, 1, 31), tmax=20),
                make_observation(date(2026, 2, 1), tmax=30),
            ],
            date(2026, 1, 1),
            date(2026, 2, 1),
        )
        result = self.aggregate(
            daily, "monthly", date(2026, 1, 1), date(2026, 2, 1)
        )

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["period_label"], "2026-01")
        self.assertEqual(result[0]["coverage"]["TMAX"]["expected_days"], 31)
        self.assertEqual(result[1]["period_label"], "2026-02")
        self.assertEqual(result[1]["coverage"]["TMAX"]["expected_days"], 1)

    def test_annual_aggregation_groups_calendar_years(self):
        daily = self.make_daily_records(
            [
                make_observation(date(2025, 12, 31), tmax=10),
                make_observation(date(2026, 1, 1), tmax=20),
            ],
            date(2025, 12, 31),
            date(2026, 1, 1),
        )
        result = self.aggregate(
            daily, "annual", date(2025, 12, 31), date(2026, 1, 1)
        )

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["period_label"], "2025")
        self.assertEqual(result[1]["period_label"], "2026")

    def test_measurement_coverage_is_independent(self):
        observations = [
            make_observation(
                date(2026, 6, 1),
                eligible_tmax=True,
                eligible_tmin=False,
                eligible_prcp=True,
            ),
            make_observation(
                date(2026, 6, 2),
                eligible_tmax=False,
                eligible_tmin=True,
                eligible_prcp=False,
            ),
        ]

        daily = self.make_daily_records(
            observations, date(2026, 6, 1), date(2026, 6, 2)
        )
        result = self.aggregate(
            daily, "weekly", date(2026, 6, 1), date(2026, 6, 2)
        )[0]

        self.assertEqual(
            result["coverage"]["TMAX"]["eligible_observations"], 1
        )
        self.assertEqual(
            result["coverage"]["TMIN"]["eligible_observations"], 1
        )
        self.assertEqual(
            result["coverage"]["PRCP"]["eligible_observations"], 1
        )

    def test_no_eligible_values_produce_none_metrics(self):
        daily = self.make_daily_records(
            [], date(2026, 6, 1), date(2026, 6, 2)
        )
        result = self.aggregate(
            daily, "weekly", date(2026, 6, 1), date(2026, 6, 2)
        )[0]

        self.assertIsNone(result["tmax_avg_c"])
        self.assertIsNone(result["tmin_avg_c"])
        self.assertIsNone(result["tmax_high_c"])
        self.assertIsNone(result["tmin_low_c"])
        self.assertIsNone(result["prcp_total_mm"])
        self.assertEqual(result["trace_prcp_count"], 0)
        self.assertEqual(result["coverage"]["PRCP"]["coverage_pct"], 0.0)

    def test_eligible_zero_precipitation_remains_zero(self):
        observations = [
            make_observation(date(2026, 6, 1), prcp=0.0),
            make_observation(date(2026, 6, 2), prcp=0.0),
        ]

        daily = self.make_daily_records(
            observations, date(2026, 6, 1), date(2026, 6, 2)
        )
        result = self.aggregate(
            daily, "weekly", date(2026, 6, 1), date(2026, 6, 2)
        )[0]

        self.assertEqual(result["prcp_total_mm"], 0.0)

    def test_trace_precipitation_count_is_aggregated(self):
        observations = [
            make_observation(
                date(2026, 6, 1), prcp=0.0, is_trace=True
            ),
            make_observation(
                date(2026, 6, 2), prcp=0.0, is_trace=True
            ),
        ]

        daily = self.make_daily_records(
            observations, date(2026, 6, 1), date(2026, 6, 2)
        )
        result = self.aggregate(
            daily, "weekly", date(2026, 6, 1), date(2026, 6, 2)
        )[0]

        self.assertEqual(result["trace_prcp_count"], 2)

    def test_missing_calendar_days_are_included_in_coverage(self):
        daily = self.make_daily_records(
            [
                make_observation(date(2026, 6, 1)),
                make_observation(date(2026, 6, 3)),
            ],
            date(2026, 6, 1),
            date(2026, 6, 3),
        )
        result = self.aggregate(
            daily, "weekly", date(2026, 6, 1), date(2026, 6, 3)
        )[0]

        coverage = result["coverage"]["TMAX"]

        self.assertEqual(coverage["expected_days"], 3)
        self.assertEqual(coverage["eligible_observations"], 2)
        self.assertEqual(coverage["missing_or_ineligible"], 1)
        self.assertAlmostEqual(coverage["coverage_pct"], 200 / 3)

    def test_leap_year_month_has_29_expected_days(self):
        daily = self.make_daily_records(
            [],
            date(2024, 2, 1),
            date(2024, 2, 29),
        )
        result = self.aggregate(
            daily, "monthly", date(2024, 2, 1), date(2024, 2, 29)
        )[0]

        self.assertEqual(result["coverage"]["TMAX"]["expected_days"], 29)

    def test_incomplete_daily_input_raises_error(self):
        daily = self.make_daily_records(
            [make_observation(date(2026, 6, 1))],
            date(2026, 6, 1),
            date(2026, 6, 2),
        )
        daily.pop()

        with self.assertRaises(CalculationError):
            self.aggregate(
                daily, "weekly", date(2026, 6, 1), date(2026, 6, 2)
            )

    def test_invalid_interval_raises_error(self):
        daily = self.make_daily_records(
            [], date(2026, 6, 1), date(2026, 6, 1)
        )

        with self.assertRaises(CalculationError):
            self.aggregate(
                daily, "daily", date(2026, 6, 1), date(2026, 6, 1)
            )
