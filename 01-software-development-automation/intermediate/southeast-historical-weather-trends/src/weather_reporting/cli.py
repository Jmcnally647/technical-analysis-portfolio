
"""Interactive command-line interface for weather reporting."""

from datetime import date
from pathlib import Path


def _get_input(input_func=None):
    """Return the supplied input function or the built-in input."""
    return input_func or input


def _get_output(output_func=None):
    """Return the supplied output function or the built-in print."""
    return output_func or print


def select_station(stations, input_func=None, output_func=None):
    """Display approved stations and return the selected station."""

    ask = _get_input(input_func)
    show = _get_output(output_func)

    if not stations:
        raise ValueError("No weather stations are configured.")

    show("\nAvailable Weather Stations")
    show("-" * 30)

    for index, station in enumerate(stations, start=1):
        show(
            f"{index}. {station['city']}, {station['state']} "
            f"- {station['station_name']}"
        )

    while True:
        selection = ask("\nSelect a station by number: ").strip()

        try:
            selected_index = int(selection) - 1
        except ValueError:
            show("Please enter a valid station number.")
            continue

        if 0 <= selected_index < len(stations):
            return stations[selected_index]

        show("Selection is outside the available station list.")


def prompt_date(prompt, input_func=None, today=None, output_func=None):
    """Collect a valid ISO date that is not in the future."""

    ask = _get_input(input_func)
    show = _get_output(output_func)
    current_date = today or date.today()

    while True:
        value = ask(prompt).strip()

        try:
            selected_date = date.fromisoformat(value)
        except ValueError:
            show("Invalid date. Enter a date using YYYY-MM-DD.")
            continue

        if selected_date > current_date:
            show("Future dates are not permitted.")
            continue

        return selected_date


def prompt_date_range(input_func=None, today=None, output_func=None):
    """Collect a valid start and end date."""

    ask = _get_input(input_func)
    show = _get_output(output_func)

    while True:
        start_date = prompt_date(
            "Enter start date (YYYY-MM-DD): ",
            input_func=ask,
            today=today,
            output_func=show,
        )

        end_date = prompt_date(
            "Enter end date (YYYY-MM-DD): ",
            input_func=ask,
            today=today,
            output_func=show,
        )

        if start_date <= end_date:
            return start_date, end_date

        show("Start date cannot be later than end date. Please try again.")


def select_duplicate_policy(input_func=None, output_func=None):
    """Let the user select a duplicate-processing policy."""

    ask = _get_input(input_func)
    show = _get_output(output_func)

    show("\nDuplicate Record Policy")
    show("1. Standard - retain identical records; exclude conflicts")
    show("2. Strict - exclude all records in duplicate groups")
    show("3. Cancel - stop the report")

    choices = {
        "1": "standard",
        "2": "strict",
        "3": None,
    }

    while True:
        selection = ask("Select a policy (1-3): ").strip()

        if selection in choices:
            return choices[selection]

        show("Please enter 1, 2, or 3.")


def select_report_intervals(input_func=None, output_func=None):
    """Select optional summary intervals; daily data is always included."""

    ask = _get_input(input_func)
    show = _get_output(output_func)

    show("\nReport Intervals")
    show("Daily observations are always included.")
    show("Select the additional summaries to include:")
    show("1. Weekly")
    show("2. Monthly")
    show("3. Annual")
    show("Press Enter to include all summaries.")

    while True:
        selection = ask(
            "Enter choices separated by commas (1,2,3): "
        ).strip()

        if not selection:
            return ["daily", "weekly", "monthly", "annual"]

        choices = {
            "1": "weekly",
            "2": "monthly",
            "3": "annual",
        }

        selected = [item.strip() for item in selection.split(",")]

        if (
            all(item in choices for item in selected)
            and len(selected) == len(set(selected))
        ):
            return ["daily"] + [
                choices[item] for item in selected
            ]

        show("Invalid selection. Use 1, 2, and/or 3 without duplicates.")


def select_failed_batch_action(failed_batches, input_func=None,
                               output_func=None):
    """Ask how to proceed when one or more retrieval batches fail."""

    ask = _get_input(input_func)
    show = _get_output(output_func)

    show("\nNOAA Retrieval Failures")

    for batch in failed_batches:
        show(
            f"{batch['start_date']} through {batch['end_date']}: "
            f"{batch['error']}"
        )

    show("\n1. Retry failed batches")
    show("2. Continue with successfully retrieved data")
    show("3. Cancel the report")

    choices = {
        "1": "retry",
        "2": "partial",
        "3": "cancel",
    }

    while True:
        selection = ask("Select an action (1-3): ").strip()

        if selection in choices:
            return choices[selection]

        show("Please enter 1, 2, or 3.")


def confirm_overwrite(output_path, input_func=None, output_func=None):
    """Ask permission before replacing an existing report."""

    ask = _get_input(input_func)
    show = _get_output(output_func)

    path = Path(output_path)

    if not path.exists():
        return True

    while True:
        answer = ask(
            f"\nThe file already exists: {path}\n"
            "Replace it? (y/n): "
        ).strip().lower()

        if answer in ("y", "yes"):
            return True

        if answer in ("n", "no"):
            return False

        show("Please enter y or n.")


def display_progress(message, output_func=None):
    """Display a workflow progress message."""

    show = _get_output(output_func)
    show(f"\n{message}")


def display_run_result(status, output_path=None, output_func=None):
    """Display the final report status and output location."""

    show = _get_output(output_func)

    show("\nReport Run Complete")
    show("-" * 30)
    show(f"Status: {status}")

    if output_path:
        show(f"Output: {output_path}")
