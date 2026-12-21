
"""Generate formatted Excel weather reporting workbooks."""

from pathlib import Path
from datetime import datetime, date

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter


HEADER_FILL = PatternFill(
    fill_type="solid",
    fgColor="1F4E78",
)

HEADER_FONT = Font(
    bold=True,
    color="FFFFFF",
)

TITLE_FONT = Font(
    bold=True,
    size=16,
    color="1F4E78",
)

THIN_BORDER = Border(
    bottom=Side(style="thin", color="D9E2F3")
)


def _format_worksheet(worksheet):
    """Apply consistent formatting to a worksheet."""

    worksheet.freeze_panes = "A2"
    worksheet.sheet_view.showGridLines = False

    for cell in worksheet[1]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True,
        )

    worksheet.row_dimensions[1].height = 30


def _add_excel_table(worksheet, table_name):
    """Create a formatted Excel table when data rows exist."""

    if worksheet.max_row < 2 or worksheet.max_column < 1:
        return

    table = Table(
        displayName=table_name,
        ref=worksheet.dimensions,
    )

    style = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )

    table.tableStyleInfo = style
    worksheet.add_table(table)


def _adjust_column_widths(worksheet):
    """Set readable column widths based on worksheet contents."""

    for column_cells in worksheet.columns:
        column_letter = get_column_letter(
            column_cells[0].column
        )

        longest_value = max(
            (
                len(str(cell.value))
                for cell in column_cells
                if cell.value is not None
            ),
            default=10,
        )

        worksheet.column_dimensions[column_letter].width = min(
            max(longest_value + 3, 12),
            40,
        )


def _coverage_values(record, measurement):
    """Extract coverage values for one measurement."""

    coverage = record.get("coverage", {}).get(
        measurement,
        {},
    )

    return [
        coverage.get("expected_days", 0),
        coverage.get("eligible_observations", 0),
        coverage.get("missing_or_ineligible", 0),
        coverage.get("coverage_pct", 0.0) / 100,
    ]


def _create_overview(
    workbook,
    report_metadata,
    issues,
):
    """Create the report overview worksheet."""

    worksheet = workbook.active
    worksheet.title = "Overview"

    worksheet.sheet_view.showGridLines = False

    station_name = report_metadata.get(
        "station_name",
        "Not provided",
    )

    station_id = report_metadata.get(
        "station_id",
        "Not provided",
    )

    start_date = report_metadata.get(
        "start_date",
        "Not provided",
    )

    end_date = report_metadata.get(
        "end_date",
        "Not provided",
    )

    error_count = sum(
        1 for issue in issues
        if issue.get("severity", "").lower() == "error"
    )

    warning_count = sum(
        1 for issue in issues
        if issue.get("severity", "").lower() == "warning"
    )

    info_count = sum(
        1 for issue in issues
        if issue.get("severity", "").lower() in {
            "info",
            "information",
        }
    )

    if error_count:
        execution_status = "Completed with errors"
    elif warning_count:
        execution_status = "Completed with warnings"
    else:
        execution_status = "Completed successfully"

    worksheet.merge_cells("A1:B1")
    worksheet["A1"] = "Southeast Historical Weather Trends"
    worksheet["A1"].font = TITLE_FONT

    overview_rows = [
        ("Report Information", ""),
        ("Station Name", station_name),
        ("Station ID", station_id),
        ("Reporting Start Date", start_date),
        ("Reporting End Date", end_date),
        ("Report Generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        ("Execution Status", execution_status),
        ("", ""),
        ("Data Quality Summary", ""),
        ("Errors", error_count),
        ("Warnings", warning_count),
        ("Informational Notices", info_count),
    ]

    for row in overview_rows:
        worksheet.append(row)

    for row_number in (2, 10):
        worksheet.cell(row=row_number, column=1).font = Font(
            bold=True,
            color="1F4E78",
            size=12,
        )

    for row in worksheet.iter_rows(min_row=2, max_col=2):
        for cell in row:
            cell.border = THIN_BORDER
            cell.alignment = Alignment(
                vertical="center",
                wrap_text=True,
            )

    worksheet.column_dimensions["A"].width = 28
    worksheet.column_dimensions["B"].width = 45

    return worksheet


def _create_daily_worksheet(workbook, daily_records):
    """Create the daily observations worksheet."""

    worksheet = workbook.create_sheet("Daily Data")

    headers = [
        "Date",
        "Station ID",
        "TMAX (°C)",
        "TMAX Eligible",
        "TMIN (°C)",
        "TMIN Eligible",
        "PRCP (mm)",
        "PRCP Eligible",
        "Trace PRCP",
        "TMAX Coverage",
        "TMIN Coverage",
        "PRCP Coverage",
    ]

    worksheet.append(headers)

    for record in daily_records:
        worksheet.append([
            record.get("date"),
            record.get("station_id"),
            record.get("tmax_c"),
            record.get("tmax_eligible"),
            record.get("tmin_c"),
            record.get("tmin_eligible"),
            record.get("prcp_mm"),
            record.get("prcp_eligible"),
            record.get("prcp_is_trace"),
            record.get("coverage", {}).get(
                "TMAX", {}
            ).get("coverage_pct", 0) / 100,
            record.get("coverage", {}).get(
                "TMIN", {}
            ).get("coverage_pct", 0) / 100,
            record.get("coverage", {}).get(
                "PRCP", {}
            ).get("coverage_pct", 0) / 100,
        ])

    _format_worksheet(worksheet)
    _add_excel_table(worksheet, "DailyWeatherData")
    _adjust_column_widths(worksheet)

    for row in worksheet.iter_rows(min_row=2):
        row[0].number_format = "yyyy-mm-dd"

        for column_index in (9, 10, 11):
            row[column_index].number_format = "0.0%"

    return worksheet


def _create_summary_worksheet(
    workbook,
    sheet_name,
    table_name,
    summaries,
):
    """Create a weekly, monthly, or annual summary worksheet."""

    worksheet = workbook.create_sheet(sheet_name)

    headers = [
        "Period",
        "Period Start",
        "Period End",
        "Station ID",
        "Average TMAX (°C)",
        "Highest TMAX (°C)",
        "Average TMIN (°C)",
        "Lowest TMIN (°C)",
        "Total PRCP (mm)",
        "Trace PRCP Count",
        "TMAX Coverage",
        "TMAX Eligible",
        "TMAX Missing",
        "TMIN Coverage",
        "TMIN Eligible",
        "TMIN Missing",
        "PRCP Coverage",
        "PRCP Eligible",
        "PRCP Missing",
    ]

    worksheet.append(headers)

    for record in summaries:
        tmax = _coverage_values(record, "TMAX")
        tmin = _coverage_values(record, "TMIN")
        prcp = _coverage_values(record, "PRCP")

        worksheet.append([
            record.get("period_label"),
            record.get("period_start"),
            record.get("period_end"),
            record.get("station_id"),
            record.get("tmax_avg_c"),
            record.get("tmax_high_c"),
            record.get("tmin_avg_c"),
            record.get("tmin_low_c"),
            record.get("prcp_total_mm"),
            record.get("trace_prcp_count"),
            tmax[3],
            tmax[1],
            tmax[2],
            tmin[3],
            tmin[1],
            tmin[2],
            prcp[3],
            prcp[1],
            prcp[2],
        ])

    _format_worksheet(worksheet)
    _add_excel_table(worksheet, table_name)
    _adjust_column_widths(worksheet)

    for row in worksheet.iter_rows(min_row=2):
        row[1].number_format = "yyyy-mm-dd"
        row[2].number_format = "yyyy-mm-dd"

        for column_index in (10, 13, 16):
            row[column_index].number_format = "0.0%"

    return worksheet


def _create_exceptions_worksheet(workbook, issues):
    """Create the exceptions and data quality worksheet."""

    worksheet = workbook.create_sheet(
        "Exceptions & Data Quality"
    )

    headers = [
        "Date",
        "Station ID",
        "Category",
        "Measurement",
        "Severity",
        "Description",
        "Action Taken",
        "Reporting Impact",
    ]

    worksheet.append(headers)

    if not issues:
        worksheet.append([
            None,
            None,
            "Execution Status",
            None,
            "Success",
            "No issues detected. Processing completed successfully.",
            "All processing operations completed without recorded issues.",
            "No known data quality or processing impact.",
        ])
    else:
        for issue in issues:
            worksheet.append([
                issue.get("date"),
                issue.get("station_id"),
                issue.get("category", "Unclassified"),
                issue.get("measurement"),
                issue.get("severity", "Information"),
                issue.get("description", ""),
                issue.get("action_taken", ""),
                issue.get("impact", ""),
            ])

    _format_worksheet(worksheet)
    _add_excel_table(worksheet, "DataQualityIssues")
    _adjust_column_widths(worksheet)

    for row in worksheet.iter_rows(min_row=2):
        row[0].number_format = "yyyy-mm-dd"

        for cell in row:
            cell.alignment = Alignment(
                vertical="top",
                wrap_text=True,
            )

    return worksheet


def generate_excel_report(
    output_path,
    report_metadata,
    daily_records,
    weekly_summaries,
    monthly_summaries,
    annual_summaries,
    issues=None,
):
    """
    Generate and save the complete Excel reporting workbook.

    The function presents prepared datasets. It does not recalculate
    measurements or change eligibility decisions.
    """

    if issues is None:
        issues = []

    if not isinstance(issues, list):
        raise ValueError("Issues must be provided as a list.")

    if not isinstance(report_metadata, dict):
        raise ValueError("Report metadata must be a dictionary.")

    workbook = Workbook()

    _create_overview(
        workbook,
        report_metadata,
        issues,
    )

    _create_daily_worksheet(
        workbook,
        daily_records,
    )

    _create_summary_worksheet(
        workbook,
        "Weekly Summary",
        "WeeklyWeatherSummary",
        weekly_summaries,
    )

    _create_summary_worksheet(
        workbook,
        "Monthly Summary",
        "MonthlyWeatherSummary",
        monthly_summaries,
    )

    _create_summary_worksheet(
        workbook,
        "Annual Summary",
        "AnnualWeatherSummary",
        annual_summaries,
    )

    _create_exceptions_worksheet(
        workbook,
        issues,
    )

    output_file = Path(output_path)
    output_file.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    workbook.save(output_file)

    return output_file
