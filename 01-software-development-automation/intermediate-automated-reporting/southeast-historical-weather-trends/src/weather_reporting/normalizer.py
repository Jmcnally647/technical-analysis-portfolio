
"""Normalize raw NOAA daily observations into consistent records."""

from copy import deepcopy
from datetime import date
import math


MEASUREMENTS = {
    "TMAX": "tmax_c",
    "TMIN": "tmin_c",
    "PRCP": "prcp_mm",
}

ATTRIBUTE_FIELDS = (
    "mflag",
    "qflag",
    "sflag",
    "observation_time",
)


class NormalizationError(Exception):
    """Raised when a NOAA response cannot be normalized."""


def _parse_observation_date(value):
    """Convert a NOAA date string into a Python date."""

    if not isinstance(value, str):
        raise ValueError("Observation date must be a string.")

    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(
            f"Invalid observation date: {value!r}"
        ) from exc


def _parse_measurement(value, measurement_code, issues):
    """Convert a measurement value into a finite float or None."""

    if value is None or value == "":
        return None

    try:
        numeric_value = float(value)
    except (TypeError, ValueError) as exc:
        issues.append(
            f"{measurement_code}: invalid numeric value {value!r}."
        )
        return None

    if not math.isfinite(numeric_value):
        issues.append(
            f"{measurement_code}: value must be finite."
        )
        return None

    return numeric_value


def _parse_attributes(raw_attributes):
    """Parse NOAA attributes in MFLAG, QFLAG, SFLAG, time order."""

    if raw_attributes is None:
        return {
            "mflag": None,
            "qflag": None,
            "sflag": None,
            "observation_time": None,
            "attributes_available": False,
            "raw": None,
        }

    if not isinstance(raw_attributes, str):
        raise NormalizationError(
            "NOAA measurement attributes must be a string."
        )

    parts = raw_attributes.split(",")

    parts = (parts + ["", "", "", ""])[:4]

    parsed = {
        field: value.strip() or None
        for field, value in zip(ATTRIBUTE_FIELDS, parts)
    }

    parsed["attributes_available"] = True
    parsed["raw"] = raw_attributes

    return parsed


def normalize_record(raw_record):
    """Normalize one raw NOAA observation while preserving its source."""

    if not isinstance(raw_record, dict):
        raise NormalizationError(
            "Each NOAA observation must be a JSON object."
        )

    normalization_issues = []

    try:
        observation_date = _parse_observation_date(
            raw_record.get("DATE")
        )
    except ValueError as exc:
        observation_date = None
        normalization_issues.append(str(exc))

    station_id = raw_record.get("STATION")

    if not isinstance(station_id, str) or not station_id.strip():
        normalization_issues.append(
            "Missing or invalid station identifier."
        )
        station_id = None

    normalized = {
        "station_id": station_id,
        "date": observation_date,
        "source_record": deepcopy(raw_record),
        "normalization_issues": normalization_issues,
    }

    for measurement_code, normalized_field in MEASUREMENTS.items():
        measurement_issues = []

        value = _parse_measurement(
            raw_record.get(measurement_code),
            measurement_code,
            measurement_issues,
        )

        attributes = _parse_attributes(
            raw_record.get(f"{measurement_code}_ATTRIBUTES")
        )

        if not attributes["attributes_available"]:
            measurement_issues.append(
                f"{measurement_code}: source attributes unavailable."
            )

        is_trace = (
            measurement_code == "PRCP"
            and attributes["mflag"] == "T"
        )

        normalized[normalized_field] = value
        normalized[f"{measurement_code.lower()}_attributes"] = attributes
        normalized[f"{measurement_code.lower()}_is_trace"] = is_trace
        normalized[f"{measurement_code.lower()}_normalization_issues"] = (
            measurement_issues
        )

    return normalized


def normalize_records(raw_records):
    """Normalize a collection of NOAA observation records."""

    if not isinstance(raw_records, list):
        raise NormalizationError(
            "NOAA observations must be provided as a list."
        )

    return [
        normalize_record(record)
        for record in raw_records
    ]
