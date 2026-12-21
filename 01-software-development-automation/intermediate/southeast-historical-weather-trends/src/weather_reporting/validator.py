
"""Validate normalized NOAA observations and measurement eligibility."""

from copy import deepcopy
from datetime import date
import math


MEASUREMENT_FIELDS = {
    "TMAX": ("tmax_c", "tmax_attributes"),
    "TMIN": ("tmin_c", "tmin_attributes"),
    "PRCP": ("prcp_mm", "prcp_attributes"),
}


def _parse_date(value, field_name):
    """Accept a date object or ISO date string."""

    if isinstance(value, date):
        return value

    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError as exc:
            raise ValueError(
                f"{field_name} must use YYYY-MM-DD format."
            ) from exc

    raise TypeError(
        f"{field_name} must be a date or YYYY-MM-DD string."
    )


def validate_observations(
    observations,
    expected_station_id=None,
    start_date=None,
    end_date=None,
):
    """Validate observations and assign measurement-level eligibility."""

    if not isinstance(observations, list):
        raise TypeError("Observations must be provided as a list.")

    requested_start = (
        _parse_date(start_date, "start_date")
        if start_date is not None
        else None
    )

    requested_end = (
        _parse_date(end_date, "end_date")
        if end_date is not None
        else None
    )

    if (
        requested_start is not None
        and requested_end is not None
        and requested_start > requested_end
    ):
        raise ValueError("start_date cannot be later than end_date.")

    validated = []

    for original in observations:
        record = deepcopy(original)
        record_issues = []

        observation_date = record.get("date")
        station_id = record.get("station_id")

        if not isinstance(observation_date, date):
            record_issues.append("Invalid or missing observation date.")

        else:
            if (
                requested_start is not None
                and observation_date < requested_start
            ):
                record_issues.append(
                    "Observation date is before the requested start date."
                )

            if (
                requested_end is not None
                and observation_date > requested_end
            ):
                record_issues.append(
                    "Observation date is after the requested end date."
                )

        if not station_id:
            record_issues.append("Missing station identifier.")

        elif (
            expected_station_id is not None
            and station_id != expected_station_id
        ):
            record_issues.append(
                f"Unexpected station ID: {station_id}."
            )

        measurement_results = {}

        for code, (value_field, attributes_field) in (
            MEASUREMENT_FIELDS.items()
        ):
            value = record.get(value_field)
            attributes = record.get(attributes_field) or {}
            issues = list(
                record.get(
                    f"{code.lower()}_normalization_issues",
                    [],
                )
            )

            is_valid = True
            eligible = True

            if value is None:
                eligible = False

                normalization_failed = any(
                    "invalid numeric value" in issue
                    or "value must be finite" in issue
                    for issue in issues
                )

                if normalization_failed:
                    is_valid = False
                    issues.append("Measurement value could not be normalized.")
                else:
                    issues.append("Measurement is missing.")

            elif (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
            ):
                is_valid = False
                eligible = False
                issues.append("Measurement must be a finite number.")

            if code == "PRCP" and value is not None:
                if isinstance(value, (int, float)) and value < 0:
                    is_valid = False
                    eligible = False
                    issues.append(
                        "Precipitation cannot be negative."
                    )

            if code == "PRCP" and record.get("prcp_is_trace"):
                if value != 0.0:
                    is_valid = False
                    eligible = False
                    issues.append(
                        "Trace precipitation must have a zero numeric value."
                    )

            if not attributes.get("attributes_available", False):
                issues.append("Measurement attributes unavailable.")

            quality_flag = attributes.get("qflag")

            if quality_flag:
                eligible = False
                issues.append(
                    f"Nonblank quality flag: {quality_flag}."
                )

            if record_issues:
                eligible = False

            measurement_results[code] = {
                "is_valid": is_valid,
                "eligible": eligible and is_valid,
                "issues": issues,
            }

        # A maximum temperature below the minimum temperature
        # makes both temperature measurements inconsistent.
        tmax = record.get("tmax_c")
        tmin = record.get("tmin_c")

        if (
            isinstance(tmax, (int, float))
            and not isinstance(tmax, bool)
            and isinstance(tmin, (int, float))
            and not isinstance(tmin, bool)
            and tmax < tmin
        ):
            for code in ("TMAX", "TMIN"):
                measurement_results[code]["is_valid"] = False
                measurement_results[code]["eligible"] = False
                measurement_results[code]["issues"].append(
                    "Maximum temperature is below minimum temperature."
                )

        record["validation"] = {
            "record_issues": record_issues,
            "measurements": measurement_results,
        }

        validated.append(record)

    return validated
