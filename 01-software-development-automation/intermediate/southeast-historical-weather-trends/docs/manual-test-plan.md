# Southeast Historical Weather Trends
# Manual Test Plan

## 1. Purpose

This document defines manual test scenarios for evaluating the functionality, reliability, and operational behavior of the Southeast Historical Weather Trends application.

The test plan supplements the automated Python test suite by providing structured, user-executed scenarios that exercise the application's command-line interface, configuration, data retrieval, processing workflow, and Excel reporting output.

The scenarios are designed to verify both normal operating conditions and potential error conditions.

## 2. Testing Scope

Manual testing covers the following application capabilities:

- Application startup and configuration loading.
- Weather station selection.
- Reporting date-range validation.
- Duplicate-record policy selection.
- Reporting interval selection.
- NOAA data retrieval and recovery options.
- Data validation and normalization.
- Excel workbook generation.
- Output file overwrite handling.
- Exceptions and data-quality reporting.
- Logging and execution status.

## 3. Test Environment

| Component | Environment |
|---|---|
| Operating System | Windows |
| Python | Python 3.11 |
| Development Environment | Visual Studio Code |
| Execution Interface | PowerShell |
| Application | Southeast Historical Weather Trends |
| Data Source | NOAA NCEI Daily Summaries |
| Output Format | Microsoft Excel `.xlsx` |
| Automated Test Framework | Python unittest |

### 3.1 Test Prerequisites

Before executing manual tests:

1. Open the project root directory in Visual Studio Code.
2. Activate the project's virtual environment.
3. Confirm the required dependencies are installed.
4. Review the configuration files in `config`.
5. Confirm that the application can start.
6. Ensure that previously generated workbooks are backed up before testing overwrite scenarios.

Start the application using:

```powershell
python -m src.weather_reporting.main
```

### 3.2 Test Data Considerations

Manual tests should use controlled test conditions whenever possible.

Some scenarios require specific conditions, such as failed NOAA requests, duplicate observations, or missing measurements. These conditions may not occur consistently during live data retrieval.

Where a scenario cannot be reliably reproduced through the normal CLI, it should be identified as requiring controlled test data or a simulated external response.

Do not modify production configuration or application source code solely to force a test condition without preserving the original files.

## 4. Test Execution and Results

Each scenario includes a test ID, objective, execution steps, and expected result.

Record the actual result after execution and assign one of the following statuses:

| Status | Meaning |
|---|---|
| Not Run | Testing has not yet been performed. |
| Pass | Actual behavior matches the expected result. |
| Fail | Actual behavior does not match the expected result. |
| Blocked | Testing cannot proceed because a prerequisite or dependency is unavailable. |
| Not Applicable | The scenario does not apply to the current test environment. |

A scenario should not be marked Pass based solely on the expected result. It must be executed and verified.

## 5. Manual Test Scenarios

### 5.1 Application Startup and Configuration

#### MT-001 — Successful Application Startup

**Objective:** Verify that the application starts using the existing configuration.

**Steps:**
1. Open PowerShell in the project root.
2. Activate the virtual environment.
3. Execute the application startup command.
4. Observe the initial application output.

**Expected Result:**
- The application starts without an unhandled exception.
- Configuration files load successfully.
- The CLI displays the initial station selection prompt.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-002 — Invalid Configuration File

**Objective:** Verify that malformed configuration is handled appropriately.

**Steps:**
1. Back up the applicable configuration file.
2. In a controlled test copy, introduce invalid JSON syntax.
3. Start the application.
4. Observe the error handling.
5. Restore the original configuration file.

**Expected Result:**
- The application identifies the configuration problem.
- An understandable error is recorded or displayed.
- The application does not proceed using invalid configuration.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-003 — Missing Configuration File

**Objective:** Verify application behavior when a required configuration file is unavailable.

**Steps:**
1. Back up a required configuration file.
2. Temporarily move the file outside the configuration directory.
3. Start the application.
4. Observe the resulting behavior.
5. Restore the original file.

**Expected Result:**
- The missing configuration is identified.
- The application reports the problem rather than silently proceeding with incomplete configuration.
- The original configuration is restored after testing.

**Actual Result:** ____________________

**Status:** Not Run

### 5.2 Weather Station Selection

#### MT-004 — Valid Station Selection

**Objective:** Verify that an approved weather station can be selected.

**Steps:**
1. Start the application.
2. Review the available station list.
3. Enter the number associated with Augusta Bush Field.
4. Continue to the next prompt.

**Expected Result:**
- The selected station is accepted.
- The application uses the correct station identifier.
- The workflow proceeds to date-range selection.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-005 — Invalid Numeric Station Selection

**Objective:** Verify validation of an out-of-range station selection.

**Steps:**
1. Start the application.
2. Enter a numeric value greater than the number of available stations.
3. Observe the response.

**Expected Result:**
- The selection is rejected.
- An appropriate validation message is displayed.
- The application requests another selection.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-006 — Nonnumeric Station Selection

**Objective:** Verify handling of nonnumeric input.

**Steps:**
1. Start the application.
2. Enter alphabetic characters instead of a station number.
3. Observe the response.

**Expected Result:**
- The invalid input is rejected.
- The application does not terminate unexpectedly.
- Another selection is requested.

**Actual Result:** ____________________

**Status:** Not Run

### 5.3 Reporting Date Range

#### MT-007 — Valid Date Range

**Objective:** Verify acceptance of a valid historical reporting period.

**Steps:**
1. Start the application.
2. Select an approved station.
3. Enter `2024-01-01` as the start date.
4. Enter `2024-12-31` as the end date.

**Expected Result:**
- Both dates are accepted.
- The selected reporting period is retained.
- The workflow advances to duplicate policy selection.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-008 — Invalid Date Format

**Objective:** Verify rejection of dates that do not follow the required format.

**Steps:**
1. Start the application.
2. Select a station.
3. Enter a date using an unsupported format, such as `01/01/2024`.
4. Observe the response.

**Expected Result:**
- The invalid date is rejected.
- The application requests valid date input.
- The workflow does not proceed with an invalid date.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-009 — Invalid Calendar Date

**Objective:** Verify rejection of impossible calendar dates.

**Steps:**
1. Start the application.
2. Select a station.
3. Enter `2024-02-30` as the start date.
4. Observe the response.

**Expected Result:**
- The application rejects the invalid calendar date.
- A validation message is displayed.
- Corrected date input is requested.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-010 — Future Date Selection

**Objective:** Verify that future reporting dates are not accepted.

**Steps:**
1. Start the application.
2. Select a station.
3. Enter a future date as the start or end date.
4. Observe the response.

**Expected Result:**
- The future date is rejected.
- The application requests a valid historical date.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-011 — Reversed Date Range

**Objective:** Verify that the start date cannot occur after the end date.

**Steps:**
1. Start the application.
2. Select a station.
3. Enter `2025-12-31` as the start date.
4. Enter `2025-01-01` as the end date.

**Expected Result:**
- The date range is rejected.
- The application identifies the invalid date relationship.
- Corrected date input is requested.

**Actual Result:** ____________________

**Status:** Not Run

### 5.4 Duplicate Record Handling

#### MT-012 — Standard Duplicate Policy

**Objective:** Verify selection of the Standard duplicate policy.

**Steps:**
1. Start the application.
2. Proceed through station and date selection.
3. Select option `1` for Standard.
4. Complete the reporting workflow using an appropriate dataset.

**Expected Result:**
- The Standard policy is accepted.
- Identical duplicate records are retained.
- Conflicting duplicate records are excluded according to the implemented policy.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-013 — Strict Duplicate Policy

**Objective:** Verify selection of the Strict duplicate policy.

**Steps:**
1. Start the application.
2. Proceed to duplicate policy selection.
3. Select option `2` for Strict.
4. Complete the workflow using an appropriate dataset.

**Expected Result:**
- The Strict policy is accepted.
- Records belonging to duplicate groups are excluded.
- Processing results reflect the selected policy.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-014 — Duplicate-Free Dataset

**Objective:** Verify normal processing when no duplicate records are present.

**Steps:**
1. Use a dataset containing unique station/date records.
2. Execute the duplicate-handling workflow.
3. Review the resulting processed records.

**Expected Result:**
- No duplicate groups are identified.
- All otherwise valid records remain eligible for processing.
- No unnecessary duplicate-related warnings are generated.

**Actual Result:** ____________________

**Status:** Not Run

### 5.5 Reporting Interval Selection

#### MT-015 — All Reporting Intervals

**Objective:** Verify that all available reporting summaries can be selected.

**Steps:**
1. Start the application.
2. Proceed to reporting interval selection.
3. Press Enter without specifying individual options.
4. Complete the reporting run.

**Expected Result:**
- Daily observations are included.
- Weekly, monthly, and annual summaries are generated.
- The workbook contains the corresponding worksheets.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-016 — Individual Reporting Interval

**Objective:** Verify selection of a single optional summary interval.

**Steps:**
1. Start the application.
2. Select option `1` for weekly reporting.
3. Complete the reporting run.
4. Inspect the generated workbook.

**Expected Result:**
- Daily observations are included.
- Weekly reporting is included.
- Unselected optional summary worksheets are omitted according to the application design.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-017 — Multiple Reporting Intervals

**Objective:** Verify selection of multiple summary intervals.

**Steps:**
1. Start the application.
2. Enter `1,2` at the reporting interval prompt.
3. Complete the reporting run.
4. Inspect the generated workbook.

**Expected Result:**
- Daily observations are included.
- Weekly and monthly summaries are generated.
- The annual summary is omitted.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-018 — Invalid Reporting Interval Selection

**Objective:** Verify rejection of invalid or duplicate interval selections.

**Steps:**
1. Start the application.
2. Enter an unsupported selection, such as `4`.
3. Observe the response.
4. If appropriate, repeat using a duplicate selection such as `1,1`.

**Expected Result:**
- Unsupported or duplicate selections are rejected.
- The application requests valid selections.
- No unintended reporting intervals are included.

**Actual Result:** ____________________

**Status:** Not Run

### 5.6 NOAA Retrieval and Recovery

#### MT-019 — Successful NOAA Retrieval

**Objective:** Verify retrieval of historical observations from NOAA.

**Steps:**
1. Start the application.
2. Select Augusta Bush Field.
3. Enter a manageable historical date range.
4. Complete the CLI selections.
5. Allow the application to retrieve and process the observations.

**Expected Result:**
- NOAA retrieval completes successfully.
- Retrieved observations are processed.
- The application proceeds to workbook generation.
- The final execution status is displayed.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-020 — Retry Failed Retrieval Batches

**Objective:** Verify the retry option when one or more retrieval batches fail.

**Steps:**
1. Use a controlled test environment capable of simulating a failed NOAA retrieval batch.
2. Trigger a retrieval failure.
3. Select option `1` to retry failed batches.
4. Observe the retry behavior and final results.

**Expected Result:**
- The application targets failed batches for retry.
- Previously successful batches are not unnecessarily repeated.
- The final result reflects the outcome of the retry.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-021 — Continue with Successfully Retrieved Data

**Objective:** Verify partial processing when retrieval batches fail.

**Steps:**
1. Use a controlled test environment that produces at least one successful batch and one failed batch.
2. Select option `2` to continue with successfully retrieved data.
3. Allow processing to complete.
4. Review the workbook and execution status.

**Expected Result:**
- Successfully retrieved data is processed.
- Failed retrieval batches are reflected in the processing results.
- The final status identifies the partial nature of the retrieval.
- The workbook reports relevant data-quality or retrieval issues.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-022 — Cancel After Retrieval Failure

**Objective:** Verify cancellation when NOAA retrieval fails.

**Steps:**
1. Use a controlled test environment to simulate retrieval failure.
2. Select option `3` to cancel.
3. Observe the application response.

**Expected Result:**
- The reporting workflow is cancelled.
- The application does not proceed as though retrieval succeeded.
- No misleading successful report status is displayed.

**Actual Result:** ____________________

**Status:** Not Run

### 5.7 Output File Handling

#### MT-023 — Generate a New Excel Workbook

**Objective:** Verify generation of a new output workbook.

**Steps:**
1. Configure an output filename that does not already exist.
2. Execute a valid reporting run.
3. Locate the generated workbook.
4. Open it in Excel.

**Expected Result:**
- The workbook is generated successfully.
- The file is saved to the configured output location.
- The workbook opens without errors.
- Expected worksheets and report content are present.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-024 — Confirm Output File Replacement

**Objective:** Verify the overwrite confirmation workflow.

**Steps:**
1. Generate an output workbook.
2. Execute another reporting run using the same output filename.
3. When prompted, enter `y`.
4. Verify that the existing output file is replaced.

**Expected Result:**
- The application requests overwrite confirmation.
- The affirmative response is accepted.
- The output file is replaced with the newly generated report.

**Actual Result:** ____________________

**Status:** Not Run

#### MT-025 — Decline Output File Replacement

**Objective:** Verify that an existing output file is protected when replacement is declined.

**Steps:**
1. Preserve a copy of an existing workbook.
2. Start another reporting run using the same output filename.
3. When prompted, enter `n`.
4. Observe the application behavior.

**Expected Result:**
- The application respects the user's decision.
- The existing workbook is not silently overwritten.
- The application follows its implemented cancellation or alternate-output behavior.

**Actual Result:** ____________________

**Status:** Not Run

## 6. Additional Workbook and Data Quality Verification

The following checks can be performed against workbooks generated by the preceding scenarios.

### 6.1 Workbook Worksheet Verification

Confirm that:

- The Overview worksheet exists.
- The Daily Data worksheet exists.
- Optional summary worksheets match the selected reporting intervals.
- The Exceptions & Data Quality worksheet always exists.
- Worksheet names are readable and consistent.

### 6.2 Data Quality Verification

Confirm that:

- Missing source measurements are identified.
- Missing values are not incorrectly treated as valid numeric observations.
- Duplicate handling is reflected in the processed dataset.
- Informational notices are distinguishable from warnings.
- Processing errors are distinguishable from warnings.
- A run without issues explicitly reports successful processing rather than leaving the exceptions worksheet blank.

### 6.3 Calculation Verification

Compare selected workbook calculations against independently calculated values using Excel or another trusted calculation method.

Verify:

- Daily measurements match the underlying source observations.
- Weekly summaries use the expected reporting periods.
- Monthly summaries aggregate the correct calendar months.
- Annual summaries aggregate the correct years.
- Missing measurements do not distort calculations.

### 6.4 Workbook Formatting Verification

Inspect the workbook for:

- Readable column headings.
- Appropriate number formats.
- Consistent date formatting.
- Reasonable column widths.
- Clear worksheet organization.
- Usable filters or tables where implemented.

**Actual Result:** ____________________

**Status:** Not Run

## 7. Logging Verification

Review application logs after representative successful and unsuccessful execution scenarios.

Confirm that:

- Application startup is recorded.
- Processing activity is recorded.
- Retrieval failures are recorded when they occur.
- Warnings are distinguishable from errors.
- Execution completion is recorded.
- Log entries provide enough context to support troubleshooting.

**Actual Result:** ____________________

**Status:** Not Run

## 8. Test Results Summary

Use this section to track execution progress.

| Test ID | Test Scenario | Status | Notes |
|---|---|---|---|
| MT-001 | Successful Application Startup | Not Run | |
| MT-002 | Invalid Configuration File | Not Run | |
| MT-003 | Missing Configuration File | Not Run | |
| MT-004 | Valid Station Selection | Not Run | |
| MT-005 | Invalid Numeric Station Selection | Not Run | |
| MT-006 | Nonnumeric Station Selection | Not Run | |
| MT-007 | Valid Date Range | Not Run | |
| MT-008 | Invalid Date Format | Not Run | |
| MT-009 | Invalid Calendar Date | Not Run | |
| MT-010 | Future Date Selection | Not Run | |
| MT-011 | Reversed Date Range | Not Run | |
| MT-012 | Standard Duplicate Policy | Not Run | |
| MT-013 | Strict Duplicate Policy | Not Run | |
| MT-014 | Duplicate-Free Dataset | Not Run | |
| MT-015 | All Reporting Intervals | Not Run | |
| MT-016 | Individual Reporting Interval | Not Run | |
| MT-017 | Multiple Reporting Intervals | Not Run | |
| MT-018 | Invalid Reporting Interval Selection | Not Run | |
| MT-019 | Successful NOAA Retrieval | Not Run | |
| MT-020 | Retry Failed Retrieval Batches | Not Run | |
| MT-021 | Continue with Successfully Retrieved Data | Not Run | |
| MT-022 | Cancel After Retrieval Failure | Not Run | |
| MT-023 | Generate a New Excel Workbook | Not Run | |
| MT-024 | Confirm Output File Replacement | Not Run | |
| MT-025 | Decline Output File Replacement | Not Run | |

## 9. Testing Limitations

Some scenarios require controlled conditions that cannot be reliably reproduced through a normal live NOAA retrieval.

Examples include:

- Deliberately failed NOAA retrieval batches.
- Specific duplicate-record combinations.
- Invalid or missing configuration files.
- Specific data-quality conditions.

These scenarios may require controlled test data, temporary configuration changes, or simulated external responses.

Manual test results should clearly identify whether testing used live NOAA data, controlled data, or simulated responses.

The automated Python test suite remains the primary repeatable method for verifying isolated application components and controlled processing conditions.

## 10. Test Completion Criteria

Manual testing can be considered complete when:

1. All applicable scenarios have been executed.
2. Actual results have been documented.
3. Failed scenarios have been investigated.
4. Blocked or unavailable scenarios have been identified.
5. Workbook output and data-quality reporting have been reviewed.
6. No unresolved critical issues remain.

A test scenario must not be marked as passed until its expected behavior has been observed and verified.

---

**Project:** Southeast Historical Weather Trends  
**Document:** Manual Test Plan  
**Classification:** Intermediate Technical Portfolio Project  
**Purpose:** Manual Functional, Operational, and User-Acceptance Testing