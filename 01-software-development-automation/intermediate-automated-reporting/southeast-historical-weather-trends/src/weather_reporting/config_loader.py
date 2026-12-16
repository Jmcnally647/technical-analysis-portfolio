
"""Load and validate the application's weather station registry."""

import json
import math
from datetime import date
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_STATION_FILE = PROJECT_ROOT / "config" / "stations.json"


class ConfigurationError(Exception):
    """Raised when application configuration is missing or invalid."""


def load_json_file(file_path):
    """Read a JSON file and return its contents."""

    path = Path(file_path)

    if not path.is_file():
        raise ConfigurationError(
            f"Configuration file was not found: {path}"
        )

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError as exc:
        raise ConfigurationError(
            f"Invalid JSON in {path}: {exc}"
        ) from exc

    except OSError as exc:
        raise ConfigurationError(
            f"Unable to read configuration file {path}: {exc}"
        ) from exc


def _validate_station(station, index):
    """Validate the required fields of an individual station."""

    required_fields = {
        "station_id",
        "city",
        "state",
        "station_name",
        "latitude",
        "longitude",
        "elevation_m",
        "record_start",
    }

    if not isinstance(station, dict):
        raise ConfigurationError(
            f"Station entry {index} must be a JSON object."
        )

    missing = required_fields - station.keys()

    if missing:
        raise ConfigurationError(
            f"Station entry {index} is missing fields: "
            f"{', '.join(sorted(missing))}"
        )

    for field in (
        "station_id",
        "city",
        "state",
        "station_name",
    ):
        if not isinstance(station[field], str) or not station[field].strip():
            raise ConfigurationError(
                f"Station entry {index} has an invalid {field}."
            )

    for field in ("latitude", "longitude", "elevation_m"):
        value = station[field]

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ConfigurationError(
                f"Station {station['station_id']} has an invalid {field}."
            )

        if not math.isfinite(value):
            raise ConfigurationError(
                f"Station {station['station_id']} has a non-finite {field}."
            )

    if not -90 <= station["latitude"] <= 90:
        raise ConfigurationError(
            f"Station {station['station_id']} has an invalid latitude."
        )

    if not -180 <= station["longitude"] <= 180:
        raise ConfigurationError(
            f"Station {station['station_id']} has an invalid longitude."
        )

    try:
        date.fromisoformat(station["record_start"])
    except (TypeError, ValueError) as exc:
        raise ConfigurationError(
            f"Station {station['station_id']} has an invalid "
            "record_start date. Use YYYY-MM-DD."
        ) from exc


def load_stations(file_path=DEFAULT_STATION_FILE):
    """Load and validate all configured weather stations."""

    configuration = load_json_file(file_path)

    if not isinstance(configuration, dict):
        raise ConfigurationError(
            "Station configuration must contain a JSON object."
        )

    stations = configuration.get("stations")

    if not isinstance(stations, list) or not stations:
        raise ConfigurationError(
            "Station configuration must contain a non-empty stations list."
        )

    station_ids = set()

    for index, station in enumerate(stations, start=1):
        _validate_station(station, index)

        station_id = station["station_id"]

        if station_id in station_ids:
            raise ConfigurationError(
                f"Duplicate station ID found: {station_id}"
            )

        station_ids.add(station_id)

    return stations
