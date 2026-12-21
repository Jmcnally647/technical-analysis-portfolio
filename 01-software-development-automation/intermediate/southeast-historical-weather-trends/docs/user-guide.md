# Southeast Historical Weather Trends
## User Guide

## 1. Introduction

Southeast Historical Weather Trends is a Python-based reporting application that retrieves historical daily weather observations from the National Oceanic and Atmospheric Administration (NOAA).

The application processes the retrieved data, validates measurements, identifies duplicate records, calculates reporting summaries, and generates an Excel workbook.

The project demonstrates an automated data-processing and reporting workflow using publicly available historical weather data.

### Key Capabilities

- Retrieve historical daily weather observations from NOAA.
- Select an approved weather station.
- Define a reporting date range.
- Apply configurable duplicate-record handling.
- Generate daily, weekly, monthly, and annual reporting intervals.
- Identify missing measurements and data-quality issues.
- Generate a formatted Excel workbook.
- Maintain execution logs and processing results.

## 2. Prerequisites

Before running the application, ensure the following are installed:

- Windows, macOS, or Linux.
- Python 3.11 or later.
- Visual Studio Code or another Python-compatible editor (optional).
- Required Python packages listed in `requirements.txt`.
- An active internet connection for NOAA data retrieval.

## 3. Project Setup

### 3.1 Open the Project

Open the project root directory in Visual Studio Code.

### 3.2 Activate the Virtual Environment

If a virtual environment has already been created, activate it from the project root.

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3.3 Install Dependencies

Install the project dependencies:

```powershell
pip install -r requirements.txt
```

## 4. Configuration

The application uses configuration files located in the `config` directory.

| File | Purpose |
|---|---|
| `settings.json` | Defines application settings and processing behavior. |
| `stations.json` | Contains the approved weather station selection list. |

The station configuration determines which locations are available when the application runs.

Review configuration values before making changes. Invalid configuration entries may prevent the application from starting or processing data correctly.

## 5. Running the Application

Start the application from the project root directory:

```powershell
python -m src.weather_reporting.main
```

The application uses an interactive command-line workflow. Follow the prompts to configure and execute a reporting run.

<details>
<summary><strong>5.1 — Selecting a Weather Station</strong></summary>

The application displays a numbered list of approved weather stations.

Select a station by entering its corresponding number.

The application validates the selection to ensure that it is numeric and corresponds to an available station.

The selected station determines the location from which historical weather observations will be retrieved.

</details>

<details>
<summary><strong>5.2 — Defining the Reporting Date Range</strong></summary>

Enter the desired start and end dates using the ISO date format:

`YYYY-MM-DD`

Example:

- Start date: `2024-01-01`
- End date: `2025-12-31`

The application validates both dates and checks that:

- Dates follow the required format.
- Dates are valid calendar dates.
- Future dates are not selected.
- The start date is not later than the end date.

If a date is invalid, the application displays a validation message and requests corrected input.

</details>

<details>
<summary><strong>5.3 — Selecting the Duplicate Record Policy</strong></summary>

The application provides three duplicate-record handling options.

| Option | Policy | Behavior |
|---|---|---|
| 1 | Standard | Retains identical duplicate records while excluding conflicting duplicate records. |
| 2 | Strict | Excludes all records belonging to duplicate groups. |
| 3 | Cancel | Cancels the reporting operation. |

The Standard policy allows identical observations to remain in the processed dataset while preventing conflicting records from being included.

The Strict policy applies a more conservative approach by excluding every record associated with a duplicate group.

Choose the policy appropriate for the intended analysis.

</details>

<details>
<summary><strong>5.4 — Selecting Reporting Intervals</strong></summary>

Daily reporting is always included.

The application also allows optional weekly, monthly, and annual summaries.

| Option | Reporting Interval |
|---|---|
| 1 | Weekly |
| 2 | Monthly |
| 3 | Annual |

Enter one or more options separated by commas.

Example:

`1,2`

This selects weekly and monthly reporting in addition to the required daily data.

Press Enter without selecting an option to include all available reporting intervals.

The resulting workbook contains the selected summary worksheets.

</details>

<details>
<summary><strong>5.5 — Handling NOAA Retrieval Failures</strong></summary>

The application retrieves historical observations in batches. If one or more retrieval batches fail, the application presents options for handling the unsuccessful requests.

| Option | Action | Description |
|---|---|---|
| 1 | Retry failed batches | Attempts to retrieve the unsuccessful batches again. |
| 2 | Continue with available data | Continues processing using successfully retrieved data. |
| 3 | Cancel | Cancels the reporting operation. |

If the application continues with partially retrieved data, the resulting workbook may not represent the complete requested date range.

Review the processing status and Exceptions & Data Quality worksheet before using a partial report for analysis.

</details>

<details>
<summary><strong>5.6 — Confirming an Existing Output File</strong></summary>

If the configured output file already exists, the application requests confirmation before replacing it.

- Enter `Y` or `Yes` to replace the existing file.
- Enter `N` or `No` to decline the replacement.

This confirmation helps prevent accidental overwriting of previously generated reports.

</details>

<details>
<summary><strong>5.7 — Completing the Reporting Run</strong></summary>

After processing is complete, the application displays a **Report Run Complete** message.

The completion output includes the final processing status and, when available, the generated workbook location.

Review the displayed status before using the report.

A successful run does not necessarily mean that every requested source measurement was available. Warnings may be reported when NOAA data contains missing observations or other quality limitations.

</details>

## 6. Understanding the Excel Workbook

The application generates an Excel workbook containing up to six worksheets.

### 6.1 Overview

Provides a high-level summary of the reporting run, including relevant station, date-range, and processing information.

Use this worksheet as the starting point for reviewing the generated report.

### 6.2 Daily Data

Contains the processed daily weather observations retrieved for the selected station and reporting period.

This worksheet provides the underlying observation-level data used in the reporting calculations.

### 6.3 Weekly Summary

Provides aggregated weather measurements organized by reporting week.

This worksheet supports analysis of short-term weather patterns and changes over time.

### 6.4 Monthly Summary

Provides aggregated weather measurements organized by calendar month.

This worksheet supports comparisons across months and identification of broader seasonal patterns.

### 6.5 Annual Summary

Provides aggregated weather measurements organized by year.

This worksheet supports year-over-year comparisons across the selected reporting period.

### 6.6 Exceptions & Data Quality

Documents processing exceptions, data-quality findings, and informational notices identified during execution.

This worksheet distinguishes between:

- **Errors:** Conditions that prevent or interfere with successful processing.
- **Warnings:** Data-quality concerns or incomplete source measurements that may affect interpretation.
- **Information:** Relevant processing notices that do not necessarily indicate a problem.

The worksheet is included even when no issues are identified. A clean execution should explicitly report that processing completed successfully and that no issues were detected.

Review this worksheet when interpreting the workbook, particularly when the overall processing status indicates warnings or partial data retrieval.

## 7. Interpreting Processing Status

The application reports a processing status to communicate the outcome of the reporting run.

| Status | Meaning |
|---|---|
| Success | Processing completed without reported issues. |
| Success with Warnings | Processing completed, but warnings or data-quality findings were identified. |
| Partial Success | Processing completed using incomplete or partially retrieved data. |
| Failed | Processing could not complete successfully. |

A report marked **Success with Warnings** may still contain useful data. However, users should review the Exceptions & Data Quality worksheet to understand the limitations.

A report generated using partial source data should be interpreted with additional caution.

## 8. Logs and Generated Files

The application maintains execution logs to support troubleshooting and review of processing activity.

Logs provide information about application execution, processing events, and errors.

Generated Excel workbooks are saved to the configured output location.

When reviewing a completed run, consider the following:

1. Confirm the final processing status.
2. Locate and open the generated workbook.
3. Review the Overview worksheet.
4. Inspect the Exceptions & Data Quality worksheet.
5. Review the logs if unexpected behavior occurred.

## 9. Automated Testing

The project includes an automated test suite covering the application's primary components and processing workflows.

The tests validate functionality such as:

- Configuration loading and validation.
- NOAA data retrieval behavior.
- Date-range handling.
- Data normalization.
- Measurement validation.
- Duplicate-record handling.
- Reporting calculations.
- Excel workbook generation.
- Command-line interactions.
- Logging and application execution.

Run the complete test suite from the project root:

```powershell
python -