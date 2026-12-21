# Southeast Historical Weather Trends
## Data Dictionary and Calculation Rules

**Document Version:** 1.0  
**Document Status:** Finalized  
**Project Category:** Software Development and Automation  
**Project Level:** Intermediate — Automated Reporting  
**Data Provider:** National Oceanic and Atmospheric Administration (NOAA), National Centers for Environmental Information (NCEI)  
**Dataset:** Global Historical Climatology Network Daily (GHCN-Daily), accessed through the NCEI Access Data Service

---

## 1. Purpose

This document defines the data fields, normalization rules, validation requirements, analytical calculations, data-quality classifications, and reporting conventions used by the Southeast Historical Weather Trends application.

It establishes a consistent approach to processing historical daily weather observations and generating an Excel reporting workbook.

The data dictionary serves as the authoritative reference for application development and testing.

## 2. Data Source

The application retrieves historical daily observations from the NCEI Access Data Service.

**Endpoint:**

`https://www.ncei.noaa.gov/access/services/data/v1`

**Dataset:** `daily-summaries`

**Requested measurements:**

| Source Field | Description | Unit |
|---|---|---|
| DATE | Observation date | YYYY-MM-DD |
| STATION | Unique weather station identifier | Text |
| TMAX | Maximum daily temperature | Degrees Celsius (°C) |
| TMIN | Minimum daily temperature | Degrees Celsius (°C) |
| PRCP | Daily precipitation | Millimeters (mm) |

The application requests metric units and retains source attributes when available.

## 3. Source Data Attributes

The API can return attribute information associated with individual measurements.

| Attribute | Description | Handling |
|---|---|---|
| MFLAG | Measurement flag | Retain and evaluate |
| QFLAG | Quality flag | Evaluate for analytical eligibility |
| SFLAG | Source flag | Preserve for traceability |
| Observation time | Time associated with an observation, when supplied | Retain when available |

Attribute information is measurement-specific. A flag associated with precipitation must not automatically change the eligibility of the temperature measurements for the same date.

The application must parse attributes defensively and preserve the original source information where possible.

### 3.1 Important Flag Interpretations

- A blank quality flag indicates that the observation did not fail the recorded quality-assurance check. It does not guarantee that an observation is error-free.
- A precipitation measurement flag of `T` identifies trace precipitation. The observation must be retained and identified as a trace observation.
- Source flags identify source or reporting information and are not automatically quality failures.

## 4. Normalized Daily Observation Data

Source records are transformed into a normalized internal structure before analytical processing.

| Field | Data Type | Description |
|---|---|---|
| observation_date | Date | Normalized observation date |
| station_id | String | Approved station identifier |
| station_name | String | Approved station name |
| tmax_c | Decimal / Null | Maximum temperature in °C |
| tmin_c | Decimal / Null | Minimum temperature in °C |
| prcp_mm | Decimal / Null | Precipitation in mm |
| tmax_mflag | String / Null | Maximum temperature measurement flag |
| tmax_qflag | String / Null | Maximum temperature quality flag |
| tmax_sflag | String / Null | Maximum temperature source flag |
| tmin_mflag | String / Null | Minimum temperature measurement flag |
| tmin_qflag | String / Null | Minimum temperature quality flag |
| tmin_sflag | String / Null | Minimum temperature source flag |
| prcp_mflag | String / Null | Precipitation measurement flag |
| prcp_qflag | String / Null | Precipitation quality flag |
| prcp_sflag | String / Null | Precipitation source flag |
| tmax_eligible | Boolean | Whether TMAX can be used in calculations |
| tmin_eligible | Boolean | Whether TMIN can be used in calculations |
| prcp_eligible | Boolean | Whether PRCP can be used in calculations |
| tmax_is_trace | Boolean | Whether TMAX is identified as a trace observation, if applicable |
| tmin_is_trace | Boolean | Whether TMIN is identified as a trace observation, if applicable |
| prcp_is_trace | Boolean | Whether precipitation is identified as trace |
| duplicate_status | String | Duplicate classification, when applicable |

Null values represent unavailable or missing observations. They must never be converted automatically to zero.

The normalized structure must retain enough source information to explain how an observation was treated during processing.

## 5. Station Metadata

The application uses a fixed registry of approved weather stations.

| Field | Data Type | Description |
|---|---|---|
| station_id | String | Unique NOAA station identifier |
| station_name | String | Official station name |
| city | String | Associated city |
| state | String | Associated state |
| latitude | Decimal | Station latitude |
| longitude | Decimal | Station longitude |
| elevation_m | Decimal | Station elevation in meters |
| record_start_date | Date | Known beginning of station record coverage |

The application must use the approved station identifier and name consistently throughout retrieval, validation, and reporting.

A station must not be silently substituted if it returns incomplete data or becomes unavailable.

## 6. Reporting Period Definitions

The application supports four reporting intervals.

| Reporting Level | Period Definition | Grouping Rule |
|---|---|---|
| Daily | Individual calendar day | One observation date per reporting record |
| Weekly | Monday through Sunday | Monday is the first day of the reporting week |
| Monthly | Calendar month | First through last calendar day |
| Annual | Calendar year | January through December |

### 6.1 Weekly Reporting Convention

Weeks begin Monday and end Sunday.

A reporting week that crosses a month or year boundary remains one continuous weekly period.

For example, a week beginning in December and ending in January must not be split into two weekly reporting records.

### 6.2 Partial Reporting Periods

The application must respect the requested start and end dates.

If a requested date range begins or ends in the middle of a week, month, or year, only dates within the requested range count toward that reporting period.

The application must not treat dates outside the requested range as missing observations.

## 7. Analytical Calculations

All calculations must use eligible observations only.

Eligibility is determined independently for maximum temperature, minimum temperature, and precipitation.

### 7.1 Temperature Calculations

| Metric | Calculation | Reporting Levels |
|---|---|---|
| Average maximum temperature | Arithmetic mean of eligible daily TMAX values | Weekly, monthly, annual |
| Average minimum temperature | Arithmetic mean of eligible daily TMIN values | Weekly, monthly, annual |
| Highest maximum temperature | Highest eligible daily TMAX value | Weekly, monthly, annual |
| Lowest minimum temperature | Lowest eligible daily TMIN value | Weekly, monthly, annual |

Maximum and minimum temperatures must be calculated independently.

The application must not automatically calculate a daily mean temperature by averaging TMAX and TMIN. That would introduce a separate derived metric outside the approved calculation scope.

### 7.2 Precipitation Calculations

| Metric | Calculation | Reporting Levels |
|---|---|---|
| Total precipitation | Sum of eligible daily PRCP values | Weekly, monthly, annual |
| Trace observation count | Count of eligible precipitation observations flagged as trace | Weekly, monthly, annual |
| Precipitation observation count | Count of eligible daily PRCP observations | Weekly, monthly, annual |

Trace observations must be retained and identified.

The application must use the numeric value returned by the source when calculating precipitation totals. It must not invent or estimate an amount for trace precipitation.

A trace flag must remain available in the daily detail and data-quality reporting.

### 7.3 Observation Counts

The application must calculate observation counts independently for each measurement.

| Field | Description |
|---|---|
| tmax_observation_count | Number of eligible TMAX observations |
| tmin_observation_count | Number of eligible TMIN observations |
| prcp_observation_count | Number of eligible PRCP observations |

A complete day across all three measurements requires eligible TMAX, TMIN, and PRCP values.

A missing or excluded value in one measurement must not automatically invalidate the other two.

## 8. Data Coverage and Missing Observations

Coverage is calculated separately for each measurement.

**Coverage percentage:**

Eligible observation count ÷ Expected calendar day count × 100

Expected calendar days are the dates falling inside the requested reporting period and requested date range.

For partial reporting periods, the expected count includes only dates inside the requested range.

| Field | Description |
|---|---|
| expected_day_count | Number of calendar dates expected in the reporting period |
| tmax_missing_count | Number of dates without an eligible TMAX observation |
| tmin_missing_count | Number of dates without an eligible TMIN observation |
| prcp_missing_count | Number of dates without an eligible PRCP observation |
| tmax_coverage_pct | Percentage of expected dates with eligible TMAX |
| tmin_coverage_pct | Percentage of expected dates with eligible TMIN |
| prcp_coverage_pct | Percentage of expected dates with eligible PRCP |

A measurement that is missing, excluded by a quality flag, or excluded because of a conflicting duplicate does not count as eligible coverage.

The application must distinguish the reason for non-eligibility in the Data Quality worksheet.

## 9. Duplicate Record Handling

Duplicate detection is performed using the combination of station identifier, observation date, and measurement type.

The application must distinguish identical duplicate records from conflicting duplicate records.

### 9.1 Identical Duplicates

Records are considered identical only when their measurement values and relevant measurement attributes match.

The application will:

- Retain one analytical instance of the observation.
- Exclude redundant copies from analytical calculations.
- Record the duplicate detection and deduplication action.
- Include the event in the Data Quality worksheet.

Records with the same numeric value but materially different attributes must not automatically be classified as identical.

### 9.2 Conflicting Duplicates

Conflicting duplicates occur when multiple records exist for the same station, date, and measurement but contain different measurement values or otherwise materially conflicting information.

The application will:

- Preserve the original records for traceability.
- Exclude the affected measurement from analytical calculations.
- Retain unaffected measurements for that date when eligible.
- Record the conflicting values and the exclusion action.
- Generate a data-quality warning.

The application must not automatically select the first value, last value, highest value, lowest value, or average of conflicting values.

### 9.3 Duplicate Reporting Options

When duplicate records are detected, the user must have control over the reporting outcome.

The application supports the following options:

| Option | Behavior |
|---|---|
| Standard processing | Deduplicate identical records and exclude conflicting measurements from calculations. Preserve details in Data Quality. |
| Strict duplicate exclusion | Exclude all records involved in flagged duplicate groups from the analytical dataset, including otherwise identical duplicate groups. Preserve the original records and document exclusions. |
| Cancel | Stop report generation without producing a completed reporting workbook. |

Standard processing is the recommended default.

Strict duplicate exclusion provides an additional level of control for users who want a more conservative analytical dataset.

The user must also be able to review the Data Quality worksheet and rerun the report using strict duplicate exclusion.

A rerun must use the same station and date range unless the user explicitly changes those inputs.

Each run must be identifiable so that a rerun does not silently overwrite or obscure the previous report.

## 10. Data Quality Rules

The application must classify observations and processing conditions consistently.

| Condition | Analytical Treatment | Reporting Treatment |
|---|---|---|
| Valid observation with blank QFLAG | Include | Normal observation |
| Nonblank QFLAG | Exclude affected measurement | Warning and reason recorded |
| Missing measurement | Exclude affected measurement | Missing observation recorded |
| Trace precipitation | Include returned numeric value | Trace indicator retained |
| Identical duplicate | Retain one analytical instance in standard mode | Duplicate event recorded |
| Conflicting duplicate | Exclude affected measurement in standard mode | Warning and conflicting values recorded |
| Missing attribute information | Retain value if otherwise valid | Attribute availability warning |
| Source flag present | Retain value if otherwise valid | Preserve source flag |
| Invalid or unparseable measurement | Exclude affected measurement | Validation issue recorded |

Quality exclusions must be measurement-specific.

For example, an invalid TMAX observation does not automatically exclude an otherwise eligible TMIN or PRCP observation for the same date.

### 10.1 Avoiding Double-Counting

A single measurement/date may have more than one data-quality condition.

The application must retain separate condition indicators rather than counting the same issue multiple times as though it represented multiple missing observations.

The Data Quality worksheet should distinguish:

- Missing observations.
- Quality-flag exclusions.
- Invalid values.
- Identical duplicate events.
- Conflicting duplicate exclusions.
- Strict-mode duplicate exclusions.

The reporting calculations must use the final eligibility determination for each measurement.

## 11. Validation Rules

### 11.1 User Input Validation

- Station selection must match an approved station identifier.
- Start and end dates must use the expected date format.
- Dates must represent valid calendar dates.
- End date must be greater than or equal to start date.
- Future dates are not permitted.
- The selected station must have relevant record coverage for the requested period.

### 11.2 Source Data Validation

- Returned station identifiers must match the selected station.
- Observation dates must be valid and within the requested range.
- Measurement values must be parseable as numeric values or retained as missing.
- Quality and measurement attributes must be interpreted without assuming that every flag has the same meaning.
- Duplicate records must be identified before analytical aggregation.

### 11.3 Reporting Validation

- Reporting periods must follow the approved calendar conventions.
- Calculations must use eligible observations only.
- Missing values must not be converted to zero.
- Coverage percentages must not exceed 100%.
- Partial reporting periods must use the correct expected-day denominator.
- Workbook generation must complete successfully before the application reports successful completion.

## 12. Excel Workbook Structure

The application generates one Excel workbook for each successful run.

| Worksheet | Purpose |
|---|---|
| Dashboard | Key reporting metrics, selected station, requested date range, and visual summaries |
| Daily Observations | Normalized daily measurements and relevant flags |
| Weekly Summary | Monday–Sunday reporting summaries |
| Monthly Summary | Calendar-month summaries |
| Annual Summary | Calendar-year summaries |
| Data Quality | Missing observations, exclusions, duplicate records, warnings, and processing actions |
| Run Information | Station details, reporting parameters, source information, generation timestamp, and run status |

### 12.1 Dashboard

The Dashboard should present useful high-level information, including:

- Selected station and location.
- Station identifier.
- Requested reporting period.
- Average maximum and minimum temperatures.
- Total precipitation.
- Observation coverage.
- Significant data-quality warnings.
- Appropriate charts for time-based trends.

Line and bar charts should be used for time-series comparisons. Pie charts should be reserved for proportion-based information where appropriate.

### 12.2 Daily Observations

This worksheet provides the detailed observation-level data used to produce the summary worksheets.

It should retain measurement values, applicable attributes, and analytical eligibility indicators.

### 12.3 Data Quality

This worksheet must provide enough information for the user to understand the quality and processing of the dataset.

Where applicable, records should include:

- Observation date.
- Station identifier.
- Measurement type.
- Original value or conflicting values.
- Quality or measurement flags.
- Issue classification.
- Analytical action taken.
- Reason for exclusion or retention.
- Reporting impact.

### 12.4 Run Information

This worksheet must identify:

- Application and report version.
- Unique run identifier.
- Selected station identifier and name.
- Requested start and end dates.
- Data source and dataset.
- Retrieval timestamp.
- Workbook generation timestamp.
- Measurement units.
- Duplicate handling mode.
- Overall run status.

## 13. Run Status Definitions

| Status | Meaning |
|---|---|
| Success | Data retrieval, validation, processing, and workbook generation completed without reportable warnings |
| Success with Warnings | Workbook generated successfully, but data-quality issues or other warnings were identified |
| Validation Failure | User input or source data failed required validation |
| Retrieval Failure | Required source data could not be retrieved after applicable retry handling |

A report must not be marked successful if workbook generation fails.

If the user cancels report generation after reviewing a data-quality issue, the application must clearly indicate cancellation and must not present the run as a completed report.

## 14. Run Metadata and Traceability

Each report must be traceable to the inputs and processing decisions used to create it.

The application should retain the following information in the workbook:

- Unique run identifier.
- Selected station.
- Requested date range.
- Source dataset.
- Retrieval and generation timestamps.
- Measurement units.
- Duplicate handling mode.
- Data-quality summary.
- Overall run status.

Reruns must be distinguishable from previous runs. Output naming should prevent accidental loss of an earlier report.

## 15. Acronym Glossary

| Acronym | Definition |
|---|---|
| API | Application Programming Interface |
| CSV | Comma-Separated Values |
| GHCN-Daily | Global Historical Climatology Network Daily |
| JSON | JavaScript Object Notation |
| NCEI | National Centers for Environmental Information |
| NOAA | National Oceanic and Atmospheric Administration |
| PRCP | Precipitation |
| QFLAG | Quality Flag |
| MFLAG | Measurement Flag |
| SFLAG | Source Flag |
| TMAX | Maximum Temperature |
| TMIN | Minimum Temperature |

## 16. Finalized Design Decisions

The following decisions are approved for Version 1.0:

1. Temperature is reported in degrees Celsius (°C).
2. Precipitation is reported in millimeters (mm).
3. Reporting supports daily, weekly, monthly, and annual intervals.
4. Weekly reporting follows Monday–Sunday.
5. Partial reporting periods include only dates within the requested range.
6. Maximum and minimum temperature calculations are performed independently.
7. Trace precipitation is retained and identified without inventing a numeric amount.
8. Missing observations remain null and are never automatically converted to zero.
9. Coverage is calculated independently for each measurement.
10. Quality exclusions are measurement-specific.
11. Identical duplicates are deduplicated in standard processing and documented.
12. Conflicting duplicates are excluded from affected measurement calculations and documented.
13. Users can select strict duplicate exclusion or cancel report generation.
14. Users can review the Data Quality worksheet and rerun the report.
15. Every report must identify its processing parameters and run status.

## 17. Document Completion

This document establishes the finalized Version 1.0 data definitions and calculation rules for the Southeast Historical Weather Trends application.

Any future changes to field definitions, analytical calculations, quality rules, or reporting conventions should be documented through a controlled revision to this document.

**Status: Finalized — Ready for Technical Design and Implementation.**