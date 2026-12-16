
"""Retrieve daily weather observations from NOAA's NCEI Data Service."""

from datetime import date
import time

import requests

from .settings_loader import load_settings


class NOAAAPIError(Exception):
    """Raised when NOAA data cannot be retrieved or validated."""


def build_annual_date_ranges(start_date, end_date):
    """Split an inclusive date range into calendar-year segments."""

    start = _parse_date(start_date)
    end = _parse_date(end_date)

    if start > end:
        raise ValueError("Start date cannot be later than end date.")

    ranges = []
    current_start = start

    while current_start <= end:
        year_end = date(current_start.year, 12, 31)
        current_end = min(year_end, end)

        ranges.append((current_start, current_end))
        current_start = date(current_end.year + 1, 1, 1)

    return ranges


def _parse_date(value):
    """Accept a date object or an ISO YYYY-MM-DD string."""

    if isinstance(value, date):
        return value

    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError as exc:
            raise ValueError(
                f"Invalid date '{value}'. Use YYYY-MM-DD."
            ) from exc

    raise TypeError("Dates must be date objects or YYYY-MM-DD strings.")


class NOAAClient:
    """Client for retrieving NOAA Daily Summaries observations."""

    def __init__(self, settings=None, session=None, sleeper=None):
        self.settings = settings or load_settings()
        self.session = session or requests.Session()
        self.sleeper = sleeper or time.sleep

        self.noaa_settings = self.settings["noaa"]
        self.retrieval_settings = self.settings["retrieval"]

    def _build_parameters(self, station_ids, start_date, end_date):
        """Build query parameters for one NOAA request."""

        return {
            "dataset": self.noaa_settings["dataset"],
            "stations": ",".join(station_ids),
            "startDate": start_date.isoformat(),
            "endDate": end_date.isoformat(),
            "dataTypes": ",".join(self.noaa_settings["data_types"]),
            "units": self.noaa_settings["units"],
            "format": self.noaa_settings["format"],
            "includeAttributes": str(
                self.noaa_settings["include_attributes"]
            ).lower(),
        }

    def _request_batch(self, parameters):
        """Request one date batch, retrying temporary failures."""

        base_url = self.noaa_settings["base_url"]
        attempts = self.retrieval_settings["max_attempts"]
        retry_delays = self.retrieval_settings["retry_delays_seconds"]

        timeout = (
            self.retrieval_settings["connect_timeout_seconds"],
            self.retrieval_settings["read_timeout_seconds"],
        )

        for attempt in range(attempts):
            try:
                response = self.session.get(
                    base_url,
                    params=parameters,
                    timeout=timeout,
                )

                status_code = response.status_code

                if status_code == 429 or status_code >= 500:
                    raise requests.exceptions.HTTPError(
                        f"Temporary NOAA HTTP error: {status_code}",
                        response=response,
                    )

                response.raise_for_status()

                try:
                    records = response.json()
                except ValueError as exc:
                    raise NOAAAPIError(
                        "NOAA returned a response that was not valid JSON."
                    ) from exc

                if not isinstance(records, list):
                    raise NOAAAPIError(
                        "NOAA returned an unexpected response structure; "
                        "expected a list of observation records."
                    )

                if any(not isinstance(record, dict) for record in records):
                    raise NOAAAPIError(
                        "NOAA returned a record that was not a JSON object."
                    )

                return records

            except requests.exceptions.HTTPError as exc:
                status_code = (
                    exc.response.status_code
                    if exc.response is not None
                    else None
                )

                retryable = status_code == 429 or (
                    status_code is not None and status_code >= 500
                )

                if not retryable:
                    raise NOAAAPIError(
                        f"NOAA rejected the request: {exc}"
                    ) from exc

                if attempt == attempts - 1:
                    raise NOAAAPIError(
                        f"NOAA request failed after {attempts} attempts: "
                        f"{exc}"
                    ) from exc

            except requests.exceptions.RequestException as exc:
                if attempt == attempts - 1:
                    raise NOAAAPIError(
                        f"NOAA request failed after {attempts} attempts: "
                        f"{exc}"
                    ) from exc

            self.sleeper(retry_delays[attempt])

        raise NOAAAPIError("NOAA request failed unexpectedly.")

    def _validate_station_ids(self, station_ids):
        """Validate and normalize the requested station IDs."""

        if isinstance(station_ids, str):
            station_ids = [station_ids]

        if (
            not isinstance(station_ids, (list, tuple))
            or not station_ids
            or any(
                not isinstance(station_id, str) or not station_id.strip()
                for station_id in station_ids
            )
        ):
            raise ValueError(
                "Provide at least one valid NOAA station ID."
            )

        return list(dict.fromkeys(station_ids))

    def _retrieve_batch(self, station_ids, batch_start, batch_end):
        """Retrieve one annual batch using the configured request logic."""

        parameters = self._build_parameters(
            station_ids,
            batch_start,
            batch_end,
        )

        return self._request_batch(parameters)

    def get_daily_summaries(self, station_ids, start_date, end_date):
        """Retrieve daily observations for stations across a date range."""

        station_ids = self._validate_station_ids(station_ids)
        date_ranges = build_annual_date_ranges(start_date, end_date)

        all_records = []

        for batch_start, batch_end in date_ranges:
            records = self._retrieve_batch(
                station_ids,
                batch_start,
                batch_end,
            )
            all_records.extend(records)

        return all_records

    def get_daily_summaries_with_batch_results(
        self,
        station_ids,
        start_date,
        end_date,
    ):
        """Attempt every annual batch and return successes and failures."""

        station_ids = self._validate_station_ids(station_ids)
        date_ranges = build_annual_date_ranges(start_date, end_date)

        result = {
            "records": [],
            "successful_batches": [],
            "failed_batches": [],
            "is_partial": False,
        }

        for batch_start, batch_end in date_ranges:
            try:
                records = self._retrieve_batch(
                    station_ids,
                    batch_start,
                    batch_end,
                )

                result["records"].extend(records)
                result["successful_batches"].append({
                    "start_date": batch_start.isoformat(),
                    "end_date": batch_end.isoformat(),
                    "record_count": len(records),
                })

            except NOAAAPIError as exc:
                result["failed_batches"].append({
                    "start_date": batch_start.isoformat(),
                    "end_date": batch_end.isoformat(),
                    "error": str(exc),
                })

        result["is_partial"] = bool(
            result["successful_batches"]
            and result["failed_batches"]
        )

        return result

    def retry_failed_batches(self, station_ids, failed_batches):
        """Retry only the annual batches that previously failed."""

        station_ids = self._validate_station_ids(station_ids)

        result = {
            "records": [],
            "successful_batches": [],
            "failed_batches": [],
        }

        for batch in failed_batches:
            batch_start = _parse_date(batch["start_date"])
            batch_end = _parse_date(batch["end_date"])

            try:
                records = self._retrieve_batch(
                    station_ids,
                    batch_start,
                    batch_end,
                )

                result["records"].extend(records)
                result["successful_batches"].append({
                    "start_date": batch_start.isoformat(),
                    "end_date": batch_end.isoformat(),
                    "record_count": len(records),
                })

            except NOAAAPIError as exc:
                result["failed_batches"].append({
                    "start_date": batch_start.isoformat(),
                    "end_date": batch_end.isoformat(),
                    "error": str(exc),
                })

        return result
 