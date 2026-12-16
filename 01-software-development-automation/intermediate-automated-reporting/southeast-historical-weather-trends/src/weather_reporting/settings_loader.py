
"""Load and validate application settings."""

from .config_loader import (
    ConfigurationError,
    PROJECT_ROOT,
    load_json_file,
)


DEFAULT_SETTINGS_FILE = PROJECT_ROOT / "config" / "settings.json"

VALID_INTERVALS = {
    "daily",
    "weekly",
    "monthly",
    "annual",
}

REQUIRED_SECTIONS = {
    "noaa",
    "retrieval",
    "reporting",
    "cache",
    "paths",
}


def _require_section(settings, section_name):
    """Return a required settings section."""

    section = settings.get(section_name)

    if not isinstance(section, dict):
        raise ConfigurationError(
            f"Settings section '{section_name}' must be an object."
        )

    return section


def _require_positive_number(value, setting_name):
    """Validate a positive numeric setting."""

    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or value <= 0
    ):
        raise ConfigurationError(
            f"Setting '{setting_name}' must be a positive number."
        )


def validate_settings(settings):
    """Validate the application's required settings."""

    if not isinstance(settings, dict):
        raise ConfigurationError(
            "Application settings must be a JSON object."
        )

    missing_sections = REQUIRED_SECTIONS - settings.keys()

    if missing_sections:
        raise ConfigurationError(
            "Missing settings sections: "
            + ", ".join(sorted(missing_sections))
        )

    noaa = _require_section(settings, "noaa")
    retrieval = _require_section(settings, "retrieval")
    reporting = _require_section(settings, "reporting")
    cache = _require_section(settings, "cache")
    paths = _require_section(settings, "paths")

    # NOAA configuration
    if noaa.get("dataset") != "daily-summaries":
        raise ConfigurationError(
            "NOAA dataset must be 'daily-summaries'."
        )

    if noaa.get("units") != "metric":
        raise ConfigurationError(
            "NOAA units must be 'metric'."
        )

    if noaa.get("format") != "json":
        raise ConfigurationError(
            "NOAA response format must be 'json'."
        )

    if noaa.get("include_attributes") is not True:
        raise ConfigurationError(
            "NOAA include_attributes must be true."
        )

    if not isinstance(noaa.get("base_url"), str) or not noaa["base_url"].startswith("https://"):
        raise ConfigurationError(
            "NOAA base_url must be a valid HTTPS URL."
        )

    data_types = noaa.get("data_types")

    if (
        not isinstance(data_types, list)
        or set(data_types) != {"TMAX", "TMIN", "PRCP"}
        or len(data_types) != 3
    ):
        raise ConfigurationError(
            "NOAA data_types must contain TMAX, TMIN, and PRCP exactly once."
        )

    # Retrieval configuration
    _require_positive_number(
        retrieval.get("connect_timeout_seconds"),
        "connect_timeout_seconds",
    )

    _require_positive_number(
        retrieval.get("read_timeout_seconds"),
        "read_timeout_seconds",
    )

    attempts = retrieval.get("max_attempts")

    if isinstance(attempts, bool) or not isinstance(attempts, int) or attempts < 1:
        raise ConfigurationError(
            "max_attempts must be a positive integer."
        )

    delays = retrieval.get("retry_delays_seconds")

    if (
        not isinstance(delays, list)
        or len(delays) != attempts - 1
        or any(
            isinstance(delay, bool)
            or not isinstance(delay, (int, float))
            or delay < 0
            for delay in delays
        )
    ):
        raise ConfigurationError(
            "retry_delays_seconds must contain one delay "
            "for each retry after the initial attempt."
        )

    if retrieval.get("batching") != "annual":
        raise ConfigurationError(
            "Retrieval batching must be 'annual'."
        )

    # Reporting configuration
    intervals = reporting.get("default_intervals")

    if (
        not isinstance(intervals, list)
        or not intervals
        or not set(intervals).issubset(VALID_INTERVALS)
        or len(intervals) != len(set(intervals))
    ):
        raise ConfigurationError(
            "Reporting intervals must be unique valid intervals."
        )

    if reporting.get("week_starts_on") != "monday":
        raise ConfigurationError(
            "The reporting week must start on Monday."
        )

    if reporting.get("temperature_unit") != "C":
        raise ConfigurationError(
            "Temperature reporting unit must be Celsius (C)."
        )

    if reporting.get("precipitation_unit") != "mm":
        raise ConfigurationError(
            "Precipitation reporting unit must be millimeters (mm)."
        )

    # Cache configuration
    if cache.get("default_mode") != "incremental":
        raise ConfigurationError(
            "Default cache mode must be 'incremental'."
        )

    # Local application paths
    for name, value in paths.items():
        if not isinstance(value, str) or not value.strip():
            raise ConfigurationError(
                f"Application path '{name}' must be a non-empty string."
            )

    if not isinstance(cache.get("directory"), str) or not cache["directory"].strip():
        raise ConfigurationError(
            "Cache directory must be a non-empty string."
        )

    return settings


def load_settings(file_path=DEFAULT_SETTINGS_FILE):
    """Load and validate application settings."""

    settings = load_json_file(file_path)
    return validate_settings(settings)
