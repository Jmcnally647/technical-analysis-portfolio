
"""Coordinate the Southeast Historical Weather Trends application."""

from datetime import datetime
from pathlib import Path
from uuid import uuid4

from .calculations import (
    aggregate_reporting_periods,
    calculate_daily_summaries,
)
from .cli import (
    confirm_overwrite,
    display_progress,
    display_run_result,
    prompt_date_range,
    select_duplicate_policy,
    select_failed_batch_action,
    select_report_intervals,
    select_station,
)
from .config_loader import (
    PROJECT_ROOT,
    ConfigurationError,
    load_stations,
)
from .duplicate_handler import process_duplicates
from .excel_report import generate_excel_report
from .logger_config import configure_logger
from .noaa_client import NOAAAPIError, NOAAClient
from .normalizer import normalize_records
from .settings_loader import load_settings
from .validator import validate_observations


def _resolve_project_path(configured_path):
    """Resolve a configured relative path from the project root."""
    path = Path(configured_path)

    if not path.is_absolute():
        path = PROJECT_ROOT / path

    return path




def _collect_issues(observations):
    """Convert validation findings into deduplicated report issues."""
    issues = []
    seen = set()

    for record in observations:
        validation = record.get("validation", {})

        for description in validation.get("record_issues", []):
            category = "Validation"
            measurement = None
            severity = "error"

            key = (
                record.get("station_id"),
                record.get("date"),
                category,
                measurement,
                description,
            )

            if key not in seen:
                seen.add(key)
                issues.append({
                    "date": record.get("date"),
                    "station_id": record.get("station_id"),
                    "category": category,
                    "measurement": measurement,
                    "severity": severity,
                    "description": description,
                    "action_taken": "Record excluded from eligible calculations.",
                    "impact": "Record-level validation issue.",
                })

        for measurement, result in validation.get(
            "measurements", {}
        ).items():
            measurement_issues = result.get("issues", [])

            has_specific_normalization_error = any(
                "invalid numeric value" in item.lower()
                or "value must be finite" in item.lower()
                for item in measurement_issues
            )

            for description in measurement_issues:
                lowered = description.lower()

                # The normalizer already records this information.
                # Avoid repeating the same metadata notice here.
                if (
                    "source attributes unavailable" in lowered
                ):
                    continue

                if (
                    description == "Measurement value could not be normalized."
                    and has_specific_normalization_error
                ):
                    continue

                if "attributes unavailable" in lowered:
                    severity = "info"
                elif (
                    "missing" in lowered
                    or "quality flag" in lowered
                ):
                    severity = "warning"
                else:
                    severity = "error"

                key = (
                    record.get("station_id"),
                    record.get("date"),
                    "Measurement Validation",
                    measurement,
                    description,
                )

                if key in seen:
                    continue

                seen.add(key)

                issues.append({
                    "date": record.get("date"),
                    "station_id": record.get("station_id"),
                    "category": "Measurement Validation",
                    "measurement": measurement,
                    "severity": severity,
                    "description": description,
                    "action_taken": (
                        "Measurement excluded from calculations when ineligible."
                    ),
                    "impact": (
                        "See measurement eligibility and coverage in the report."
                    ),
                })

    return issues


def _build_output_path(
    output_directory,
    station_id,
    start_date,
    end_date,
    run_id,
):
    """Create a unique output filename for this report run."""
    filename = (
        f"weather_trends_{station_id}_"
        f"{start_date.isoformat()}_"
        f"{end_date.isoformat()}_{run_id}.xlsx"
    )

    return output_directory / filename


def run_application():
    """Run the interactive weather reporting workflow."""
    run_id = uuid4().hex[:12]
    logger = None
    output_path = None

    try:
        settings = load_settings()

        log_directory = _resolve_project_path(
            settings["paths"]["log_directory"]
        )

        logger = configure_logger(log_directory)
        logger.info("Starting weather reporting run %s", run_id)

        display_progress("Loading approved weather stations...")
        stations = load_stations()
        station = select_station(stations)

        display_progress("Collecting reporting dates...")
        start_date, end_date = prompt_date_range()

        display_progress("Selecting duplicate-record policy...")
        duplicate_policy = select_duplicate_policy()

        if duplicate_policy is None:
            display_run_result("Run cancelled")
            logger.info("Run %s cancelled during duplicate-policy selection.", run_id)
            return 0

        intervals = select_report_intervals()

        display_progress("Initializing NOAA data retrieval...")
        client = NOAAClient(settings=settings)

        logger.info(
            "Run %s: station=%s, start=%s, end=%s",
            run_id,
            station["station_id"],
            start_date,
            end_date,
        )

       
        retrieval_result = client.get_daily_summaries_with_batch_results(
            [station["station_id"]],
            start_date,
            end_date,
        )

        raw_records = retrieval_result["records"]
        successful_batches = retrieval_result["successful_batches"]
        failed_batches = retrieval_result["failed_batches"]

        logger.info(
            "Run %s: retrieved %s source records across %s successful batches.",
            run_id,
            len(raw_records),
            len(successful_batches),
        )

        while failed_batches:
            logger.warning(
                "Run %s: %s annual retrieval batch(es) failed.",
                run_id,
                len(failed_batches),
            )

            for batch in failed_batches:
                logger.warning(
                    "Run %s: failed batch %s through %s: %s",
                    run_id,
                    batch["start_date"],
                    batch["end_date"],
                    batch["error"],
                )

            action = select_failed_batch_action(failed_batches)

            if action == "cancel":
                display_run_result("Run cancelled")
                logger.info(
                    "Run %s cancelled after NOAA batch retrieval failure.",
                    run_id,
                )
                return 0

            if action == "partial":
                logger.warning(
                    "Run %s continuing with partial NOAA data.",
                    run_id,
                )
                break

            if action == "retry":
                logger.info(
                    "Run %s retrying %s failed batch(es).",
                    run_id,
                    len(failed_batches),
                )

                retry_result = client.retry_failed_batches(
                    [station["station_id"]],
                    failed_batches,
                )

                raw_records.extend(retry_result["records"])
                successful_batches.extend(
                    retry_result["successful_batches"]
                )
                failed_batches = retry_result["failed_batches"]

                logger.info(
                    "Run %s: retry retrieved %s additional records; "
                    "%s batch(es) remain unsuccessful.",
                    run_id,
                    len(retry_result["records"]),
                    len(failed_batches),
                )

        retrieval_is_partial = bool(failed_batches)

        if not raw_records:
            raise NOAAAPIError(
                "NOAA retrieval produced no records. "
                "No report can be generated."
            )


        display_progress("Normalizing NOAA observations...")
        normalized = normalize_records(raw_records)

        display_progress("Validating observations and measurement eligibility...")
        validated = validate_observations(
            normalized,
            expected_station_id=station["station_id"],
            start_date=start_date,
            end_date=end_date,
        )

        issues = _collect_issues(validated)

        for batch in failed_batches:
            issues.append({
                "date": batch["start_date"],
                "station_id": station["station_id"],
                "category": "Data Retrieval",
                "measurement": None,
                "severity": "warning",
                "description": (
                    f"NOAA data retrieval failed for the period "
                    f"{batch['start_date']} through {batch['end_date']}: "
                    f"{batch['error']}"
                ),
                "action_taken": (
                    "Annual batch was not included in the report."
                ),
                "impact": (
                    "The report contains partial data and does not "
                    "represent the complete requested date range."
                ),
            })

        display_progress("Applying duplicate-record policy...")
        duplicate_result = process_duplicates(
            validated,
            policy=duplicate_policy,
        )

        processed_observations = duplicate_result["observations"]

        duplicate_summary = duplicate_result.get("summary", {})
        logger.info(
            "Run %s: duplicate processing summary: %s",
            run_id,
            duplicate_summary,
        )

        display_progress("Calculating daily weather results...")
        daily_records = calculate_daily_summaries(
            processed_observations,
            start_date,
            end_date,
            station["station_id"],
        )

        weekly_summaries = []
        monthly_summaries = []
        annual_summaries = []

        if "weekly" in intervals:
            display_progress("Calculating weekly summaries...")
            weekly_summaries = aggregate_reporting_periods(
                daily_records,
                "weekly",
                start_date,
                end_date,
            )

        if "monthly" in intervals:
            display_progress("Calculating monthly summaries...")
            monthly_summaries = aggregate_reporting_periods(
                daily_records,
                "monthly",
                start_date,
                end_date,
            )

        if "annual" in intervals:
            display_progress("Calculating annual summaries...")
            annual_summaries = aggregate_reporting_periods(
                daily_records,
                "annual",
                start_date,
                end_date,
            )

        if retrieval_is_partial:
            status = "Partial Success"
        elif issues or duplicate_result.get("actions"):
            status = "Success with Warnings"
        else:
            status = "Success"

        output_directory = _resolve_project_path(
            settings["paths"]["output_directory"]
        )

        output_path = _build_output_path(
            output_directory,
            station["station_id"],
            start_date,
            end_date,
            run_id,
        )

        if not confirm_overwrite(output_path):
            display_run_result("Run cancelled")
            logger.info("Run %s cancelled before report generation.", run_id)
            return 0

        report_metadata = {
            "run_id": run_id,
            "station_name": station["station_name"],
            "station_id": station["station_id"],
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "dataset": settings["noaa"]["dataset"],
            "data_source": "NOAA NCEI Access Data Service",
            "duplicate_policy": duplicate_policy,
            "status": status,
        }

        display_progress("Generating Excel workbook...")
        saved_path = generate_excel_report(
            output_path=output_path,
            report_metadata=report_metadata,
            daily_records=daily_records,
            weekly_summaries=weekly_summaries,
            monthly_summaries=monthly_summaries,
            annual_summaries=annual_summaries,
            issues=issues,
        )

        logger.info(
            "Run %s completed with status %s. Report: %s",
            run_id,
            status,
            saved_path,
        )

        display_run_result(status, saved_path)
        return 0

    except ConfigurationError as exc:
        message = f"Configuration failure: {exc}"
        if logger:
            logger.exception(message)
        display_run_result("Configuration Failure")
        print(message)
        return 1

    except NOAAAPIError as exc:
        message = f"NOAA retrieval failure: {exc}"
        if logger:
            logger.exception(message)
        display_run_result("Retrieval Failure")
        print(message)
        return 1

    except Exception as exc:
        message = f"Application failure: {exc}"
        if logger:
            logger.exception(message)
        else:
            print(message)

        display_run_result("Application Failure", output_path)
        return 1


def main():
    """Application entry point."""
    return run_application()


if __name__ == "__main__":
    raise SystemExit(main())
