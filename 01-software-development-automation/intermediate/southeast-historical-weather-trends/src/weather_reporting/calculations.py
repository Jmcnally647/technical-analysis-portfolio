
"""Calculate daily weather summaries and measurement coverage."""

from datetime import date, timedelta
import math


MEASUREMENTS = {
    "TMAX": "tmax_c",
    "TMIN": "tmin_c",
    "PRCP": "prcp_mm",
}


class CalculationError(Exception):
    """Raised when calculation inputs are invalid or inconsistent."""


def _parse_date(value, field_name):
    """Accept a date object or ISO-formatted date string."""

    if isinstance(value, date):
        return value

    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError as exc:
            raise CalculationError(
                f"{field_name} must use YYYY-MM-DD format."
            ) from exc

    raise CalculationError(
        f"{field_name} must be a date or YYYY-MM-DD string."
    )


def _is_eligible(record, measurement_code):
    """Return the final eligibility decision for one measurement."""

    validation = record.get("validation", {})
    measurements = validation.get("measurements", {})
    result = measurements.get(measurement_code, {})

    return result.get("eligible") is True


def _eligible_value(record, measurement_code):
    """Return an eligible finite numeric value, or None."""

    field = MEASUREMENTS[measurement_code]

    if not _is_eligible(record, measurement_code):
        return None

    value = record.get(field)

    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
    ):
        return None

    return float(value)


def _create_daily_record(station_id, observation_date):
    """Create a daily record, including independent coverage fields."""

    daily = {
        "station_id": station_id,
        "date": observation_date,
        "tmax_c": None,
        "tmin_c": None,
        "prcp_mm": None,
        "tmax_eligible": False,
        "tmin_eligible": False,
        "prcp_eligible": False,
        "prcp_is_trace": False,
        "trace_prcp_count": 0,
        "coverage": {},
    }

    for code in MEASUREMENTS:
        daily["coverage"][code] = {
            "expected_days": 1,
            "eligible_observations": 0,
            "missing_or_ineligible": 1,
            "coverage_pct": 0.0,
        }

    return daily


def calculate_daily_summaries(
    observations,
    start_date,
    end_date,
    station_id,
):
    """
    Produce one daily record for every requested calendar date.

    Only measurements marked eligible by validation and duplicate
    processing contribute to analytical values.
    """

    if not isinstance(observations, list):
        raise CalculationError(
            "Observations must be provided as a list."
        )

    if not isinstance(station_id, str) or not station_id.strip():
        raise CalculationError(
            "A valid station ID is required."
        )

    requested_start = _parse_date(start_date, "start_date")
    requested_end = _parse_date(end_date, "end_date")

    if requested_start > requested_end:
        raise CalculationError(
            "start_date cannot be later than end_date."
        )

    # Create every expected calendar date, including dates
    # for which NOAA returned no observation.
    daily_records = {}

    current_date = requested_start

    while current_date <= requested_end:
        daily_records[current_date] = _create_daily_record(
            station_id,
            current_date,
        )
        current_date += timedelta(days=1)

    # Apply eligible observations to their corresponding dates.
    for observation in observations:
        if not isinstance(observation, dict):
            raise CalculationError(
                "Each observation must be a dictionary."
            )

        observation_date = observation.get("date")

        # Invalid dates cannot be assigned to a reporting day.
        if not isinstance(observation_date, date):
            continue

        # Ignore observations outside the requested reporting range.
        if observation_date not in daily_records:
            continue

        if observation.get("station_id") != station_id:
            raise CalculationError(
                "Observation station ID does not match "
                "the requested station."
            )

        daily = daily_records[observation_date]

        for code, field in MEASUREMENTS.items():
            value = _eligible_value(observation, code)

            if value is None:
                continue

            eligible_field = f"{code.lower()}_eligible"

            # Duplicate processing should already have resolved
            # competing observations before calculations begin.
            if daily[eligible_field]:
                existing_value = daily[field]

                if existing_value != value:
                    raise CalculationError(
                        f"Multiple conflicting eligible {code} "
                        f"observations for {observation_date}."
                    )

                # An identical eligible value must not inflate
                # daily coverage or precipitation totals.
                continue

            daily[field] = value
            daily[eligible_field] = True

            coverage = daily["coverage"][code]
            coverage["eligible_observations"] = 1
            coverage["missing_or_ineligible"] = 0
            coverage["coverage_pct"] = 100.0

            if code == "PRCP" and observation.get("prcp_is_trace"):
                daily["prcp_is_trace"] = True
                daily["trace_prcp_count"] = 1

    return list(daily_records.values())

def aggregate_reporting_periods(
    daily_records,
    interval,
    start_date,
    end_date,
):
    """
    Aggregate daily records into weekly, monthly, or annual summaries.

    Weekly periods run Monday through Sunday. Coverage is calculated
    only for calendar dates inside the requested date range.
    """

    supported_intervals = {"weekly", "monthly", "annual"}

    if interval not in supported_intervals:
        raise CalculationError(
            "interval must be weekly, monthly, or annual."
        )

    if not isinstance(daily_records, list):
        raise CalculationError(
            "Daily records must be provided as a list."
        )

    requested_start = _parse_date(start_date, "start_date")
    requested_end = _parse_date(end_date, "end_date")

    if requested_start > requested_end:
        raise CalculationError(
            "start_date cannot be later than end_date."
        )

    expected_dates = set()
    current_date = requested_start

    while current_date <= requested_end:
        expected_dates.add(current_date)
        current_date += timedelta(days=1)

    records_by_date = {}

    for record in daily_records:
        if not isinstance(record, dict):
            raise CalculationError(
                "Each daily record must be a dictionary."
            )

        record_date = record.get("date")

        if not isinstance(record_date, date):
            raise CalculationError(
                "Each daily record must contain a valid date."
            )

        if record_date not in expected_dates:
            raise CalculationError(
                "Daily record contains a date outside the requested range."
            )

        if record_date in records_by_date:
            raise CalculationError(
                f"Duplicate daily record for {record_date}."
            )

        records_by_date[record_date] = record

    missing_dates = expected_dates - set(records_by_date)

    if missing_dates:
        raise CalculationError(
            "Daily records are incomplete. Missing dates include: "
            + ", ".join(str(day) for day in sorted(missing_dates)[:5])
        )

    station_ids = {
        record.get("station_id")
        for record in daily_records
    }

    if len(station_ids) != 1 or None in station_ids:
        raise CalculationError(
            "Daily records must belong to exactly one station."
        )

    station_id = next(iter(station_ids))

    def get_period_key(day):
        if interval == "weekly":
            return day - timedelta(days=day.weekday())

        if interval == "monthly":
            return date(day.year, day.month, 1)

        return date(day.year, 1, 1)

    grouped_records = {}

    for day in sorted(records_by_date):
        period_key = get_period_key(day)
        grouped_records.setdefault(period_key, []).append(
            records_by_date[day]
        )

    summaries = []

    for period_key, records in sorted(grouped_records.items()):
        if interval == "weekly":
            calendar_start = period_key
            calendar_end = period_key + timedelta(days=6)
            period_label = (
                f"{period_key.isocalendar().year}-"
                f"W{period_key.isocalendar().week:02d}"
            )

        elif interval == "monthly":
            calendar_start = period_key
            if period_key.month == 12:
                next_period = date(period_key.year + 1, 1, 1)
            else:
                next_period = date(
                    period_key.year,
                    period_key.month + 1,
                    1,
                )
            calendar_end = next_period - timedelta(days=1)
            period_label = period_key.strftime("%Y-%m")

        else:
            calendar_start = period_key
            calendar_end = date(period_key.year, 12, 31)
            period_label = str(period_key.year)

        actual_start = max(calendar_start, requested_start)
        actual_end = min(calendar_end, requested_end)

        summary = {
            "station_id": station_id,
            "interval": interval,
            "period_label": period_label,
            "period_start": actual_start,
            "period_end": actual_end,
            "tmax_avg_c": None,
            "tmin_avg_c": None,
            "tmax_high_c": None,
            "tmin_low_c": None,
            "prcp_total_mm": None,
            "trace_prcp_count": 0,
            "coverage": {},
        }

        eligible_values = {
            "TMAX": [],
            "TMIN": [],
            "PRCP": [],
        }

        trace_count = 0

        for record in records:
            for code, field in MEASUREMENTS.items():
                eligible_field = f"{code.lower()}_eligible"

                if record.get(eligible_field) is True:
                    value = record.get(field)

                    if (
                        isinstance(value, bool)
                        or not isinstance(value, (int, float))
                        or not math.isfinite(value)
                    ):
                        raise CalculationError(
                            f"Eligible {code} value is invalid."
                        )

                    eligible_values[code].append(float(value))

            trace_count += record.get("trace_prcp_count", 0)

        tmax_values = eligible_values["TMAX"]
        tmin_values = eligible_values["TMIN"]
        prcp_values = eligible_values["PRCP"]

        if tmax_values:
            summary["tmax_avg_c"] = (
                sum(tmax_values) / len(tmax_values)
            )
            summary["tmax_high_c"] = max(tmax_values)

        if tmin_values:
            summary["tmin_avg_c"] = (
                sum(tmin_values) / len(tmin_values)
            )
            summary["tmin_low_c"] = min(tmin_values)

        if prcp_values:
            summary["prcp_total_mm"] = sum(prcp_values)

        summary["trace_prcp_count"] = trace_count

        for code, values in eligible_values.items():
            eligible_count = len(values)
            expected_count = (actual_end - actual_start).days + 1
            missing_count = expected_count - eligible_count

            summary["coverage"][code] = {
                "expected_days": expected_count,
                "eligible_observations": eligible_count,
                "missing_or_ineligible": missing_count,
                "coverage_pct": (
                    eligible_count / expected_count * 100
                ),
            }

        summaries.append(summary)

    return summaries
