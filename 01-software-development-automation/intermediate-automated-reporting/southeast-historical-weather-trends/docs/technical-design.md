# Southeast Historical Weather Trends
## Technical Design

**Document Version:** 1.0  
**Document Status:** Final — Approved for Implementation  
**Project Category:** Software Development and Automation  
**Project Level:** Intermediate — Automated Reporting  
**Data Provider:** National Oceanic and Atmospheric Administration (NOAA)  
**Data Service:** National Centers for Environmental Information (NCEI) Access Data Service  
**Dataset:** Global Historical Climatology Network Daily (GHCN-Daily)  
**Implementation Language:** Python 3.11.2  

---

## Document Navigation

This document uses collapsible sections to keep the design readable while retaining implementation detail. Expand a section to review its contents.

- [1. Purpose and Design Objectives](#1-purpose-and-design-objectives)
- [2. Application Architecture](#2-application-architecture)
- [3. Data Retrieval and Request Handling](#3-data-retrieval-and-request-handling)
- [4. Normalization, Validation, and Duplicate Processing](#4-normalization-validation-and-duplicate-processing)
- [5. Reporting and Calculation Workflow](#5-reporting-and-calculation-workflow)
- [6. Cache and Refresh Management](#6-cache-and-refresh-management)
- [7. Excel Workbook Generation](#7-excel-workbook-generation)
- [8. Error Handling, Logging, and Output Management](#8-error-handling-logging-and-output-management)
- [9. Test Strategy and Acceptance Criteria](#9-test-strategy-and-acceptance-criteria)
- [10. Dependencies, Environment, and Security](#10-dependencies-environment-and-security)
- [11. Implementation Sequence](#11-implementation-sequence)
- [12. Approved Design Decisions and Scope Boundaries](#12-approved-design-decisions-and-scope-boundaries)
- [13. Document Completion Criteria and Revision History](#13-document-completion-criteria-and-revision-history)

---

## 1. Purpose and Design Objectives

<details open>
<summary><strong>1.1 Purpose</strong></summary>

This document defines the technical architecture, application components, data-retrieval and processing sequence, reporting workflow, cache behavior, error-handling strategy, testing approach, and implementation boundaries for the Southeast Historical Weather Trends application.

The application retrieves historical daily weather observations for one approved Southeast United States weather station per run, evaluates and processes the observations, and generates an Excel report containing daily observations and selected summary intervals.

</details>

<details open>
<summary><strong>1.2 Design Objectives</strong></summary>

The primary objectives are to:

1. Retrieve historical observations from the public NCEI Access Data Service.
2. Support a fixed, researched list of weather stations.
3. Validate user input, station identity, source responses, and observation values.
4. Preserve source records and attributes needed for traceability.
5. Apply consistent measurement-quality and duplicate-handling rules.
6. Support incremental local caching and an auditable refresh process.
7. Calculate daily, weekly, monthly, and annual reporting results.
8. Generate a formatted Excel workbook with data-quality and run information.
9. Provide understandable prompts, warnings, and execution outcomes.
10. Support repeatable automated testing and controlled live-service verification.

</details>

<details>
<summary><strong>1.3 Design Principles</strong></summary>

- **Modularity:** Keep retrieval, normalization, validation, duplicate handling, calculations, reporting, and orchestration in separate components.
- **Traceability:** Preserve source values, attributes, retrieval details, and processing decisions.
- **Measurement-level quality:** Evaluate TMAX, TMIN, and PRCP independently.
- **No silent correction:** Do not replace missing values with zero, invent trace-precipitation amounts, or silently resolve conflicting observations.
- **Local-first operation:** Keep runtime cache, logs, and generated reports on the user's machine and out of source control.
- **Minimal dependencies:** Use only the external packages required for HTTP retrieval and Excel workbook generation.
- **User control:** Ask the user to choose how to proceed when duplicate groups or failed retrieval ranges require a meaningful decision.
- **Proportionate scope:** Deliver a reliable intermediate-level reporting utility without unnecessary infrastructure or frameworks.

</details>

## 2. Application Architecture

<details open>
<summary><strong>2.1 High-Level Architecture</strong></summary>

The application uses a modular, sequential processing architecture with local cache support.

The user starts the application through a guided command-line interface (CLI). The application validates the requested station, date range, and reporting options; checks the NCEI service; retrieves missing or refreshed data in annual batches; normalizes and validates observations; resolves duplicate groups according to the user's selection; calculates reporting datasets; and creates an Excel workbook.

The cache is a separate local data layer. It supports reuse of previously retrieved source observations and controlled refreshes without making the Excel workbook itself the data store.

```mermaid
flowchart TD
    A["User"] --> B["Guided Command-Line Interface"]
    B --> C["Configuration and Input Validation"]
    C --> D["NCEI Preflight"]
    D --> E["Cache Assessment"]
    E --> F["Annual Data Retrieval"]
    F --> G["Raw Response Cache"]
    G --> H["Normalization"]
    H --> I["Data and Quality Validation"]
    I --> J["Duplicate Detection and User Selection"]
    J --> K["Eligibility and Coverage"]
    K --> L["Daily / Weekly / Monthly / Annual Calculations"]
    L --> M["Excel Workbook Generation"]
    M --> N["Workbook Verification"]
    N --> O["Final Run Status and Output"]
    B --> P["Rotating Application Log"]
    D --> P
    F --> P
    H --> P
    I --> P
    J --> P
    K --> P
    M --> P
    N --> P
```

</details>

<details open>
<summary><strong>2.2 Project Structure</strong></summary>

```text
southeast-historical-weather-trends/
├── config/
│   └── stations.json
├── data/
│   ├── cache/
│   │   └── <station_id>/
│   │       ├── <year>.json
│   │       └── refresh_history.jsonl
│   └── sample/
├── docs/
│   ├── data-dictionary.md
│   ├── station-research.md
│   ├── technical-design.md
│   └── user-guide.md
├── logs/
├── output/
├── src/
│   └── weather_reporting/
│       ├── __init__.py
│       ├── main.py
│       ├── cli.py
│       ├── noaa_client.py
│       ├── normalizer.py
│       ├── validator.py
│       ├── duplicate_handler.py
│       ├── calculations.py
│       ├── excel_report.py
│       └── logger_config.py
├── tests/
│   ├── fixtures/
│   ├── test_noaa_client.py
│   ├── test_normalizer.py
│   ├── test_validator.py
│   ├── test_duplicate_handler.py
│   ├── test_calculations.py
│   ├── test_cache.py
│   └── test_excel_report.py
├── .gitignore
├── README.md
├── requirements.md
└── requirements.txt
```

The `data/cache/`, `logs/`, and `output/` directories are runtime locations and their contents are excluded from Git commits. Selected synthetic examples may be committed under `data/sample/` and `tests/fixtures/`.

A local `.env` file and `.env.example` are unnecessary for the current implementation because the selected public endpoint does not require credentials.

</details>

<details>
<summary><strong>2.3 Python Module Responsibilities</strong></summary>

| Module | Primary responsibility |
|---|---|
| `main.py` | Application entry point and workflow orchestration |
| `cli.py` | Guided prompts, user selections, progress, and final status |
| `noaa_client.py` | NCEI preflight, annual requests, retries, response checks, and retrieval errors |
| `normalizer.py` | Converts source responses into normalized observations |
| `validator.py` | Input, station, date, response, and measurement validation |
| `duplicate_handler.py` | Duplicate classification and selected duplicate policy |
| `calculations.py` | Measurement eligibility, coverage, and reporting calculations |
| `excel_report.py` | Workbook creation, formatting, charts, and verification |
| `logger_config.py` | Logging configuration, formatting, rotation, and retention |

The approved station registry is maintained in `config/stations.json`, rather than embedded in application logic. The main application coordinates the modules; it should not contain the detailed implementation of each processing stage.

</details>

<details>
<summary><strong>2.4 Data Structures and Component Boundaries</strong></summary>

The application uses standard Python data structures and JSON for local configuration and cache serialization.

A normalized observation must retain, at minimum:

- Station identifier and observation date.
- TMAX, TMIN, and PRCP values, where present.
- Measurement attributes, including measurement flags, quality flags, and source flags where returned.
- Source and retrieval context sufficient to trace the observation.
- Measurement-specific validation and analytical eligibility results.

The `data-dictionary.md` document is the authoritative reference for field definitions, units, null handling, and calculation rules.

The raw source response, normalized observations, and analytical dataset have distinct purposes:

- **Raw source response:** Retains the service response and returned attributes.
- **Normalized observations:** Represents parsed source observations in a consistent internal structure.
- **Analytical dataset:** Contains measurements eligible for the selected reporting run after validation and duplicate processing.

The workbook generator receives prepared reporting datasets and quality details. It does not make independent eligibility decisions or retrieve data.

</details>

<details>
<summary><strong>2.5 Architecture Boundaries</strong></summary>

The application is a local Python utility. It does not require a database, web server, hosted API, graphical user interface, scheduler, background service, user accounts, dynamic station discovery, forecasting, live-weather functionality, browser automation, or artificial intelligence services.

</details>

## 3. Data Retrieval and Request Handling

<details open>
<summary><strong>3.1 Data Source and Endpoint</strong></summary>

The application retrieves daily observations from NOAA's Global Historical Climatology Network Daily (GHCN-Daily) dataset through the NCEI Access Data Service.

**Endpoint:**

`https://www.ncei.noaa.gov/access/services/data/v1`

The service accepts Hypertext Transfer Protocol Secure (HTTPS) GET requests and can return JavaScript Object Notation (JSON). The application uses the `requests` package for HTTP communication.

**Authentication:** The selected Access Data Service requests were tested successfully without an API token. The application does not request, store, or transmit a token. This endpoint must not be confused with the separate Climate Data Online (CDO) API, which uses a different authentication model.

</details>

<details open>
<summary><strong>3.2 Request Parameters</strong></summary>

| Parameter | Purpose | Application value |
|---|---|---|
| `dataset` | Selects the dataset | `daily-summaries` |
| `stations` | Identifies the station | Selected approved station ID |
| `startDate` | First requested date | Validated request or batch start |
| `endDate` | Last requested date | Validated request or batch end |
| `dataTypes` | Selects measurements | `TMAX,TMIN,PRCP` |
| `units` | Sets measurement units | `metric` |
| `format` | Sets response format | `json` |
| `includeAttributes` | Requests measurement attributes | `true` |

Each report run uses one approved station. The user selects another station by starting another run.

</details>

<details open>
<summary><strong>3.3 Approved Station Registry</strong></summary>

The application uses a fixed station registry. Station identifiers and metadata were researched and checked for the project. Runtime station discovery and user-entered arbitrary station identifiers are outside scope.

| Location | Station ID | Station name | Latitude | Longitude | Elevation (m) | Record begins |
|---|---|---|---:|---:|---:|---|
| Augusta, GA | `USW00003820` | AUGUSTA BUSH FIELD AIRPORT | 33.36517 | -81.96353 | 40.9 | 1942-12-01 |
| Atlanta, GA | `USW00013874` | ATLANTA HARTSFIELD JACKSON INTERNATIONAL AIRPORT | 33.62972 | -84.44224 | 308.2 | 1930-01-01 |
| Savannah, GA | `USW00003822` | SAVANNAH HILTON HEAD INTERNATIONAL AIRPORT | 32.13133 | -81.20230 | 8.7 | 1948-01-01 |
| Charleston, SC | `USW00013880` | CHARLESTON INTL. AIRPORT | 32.89945 | -80.04070 | 11.8 | 1937-03-01 |
| Columbia, SC | `USW00013883` | COLUMBIA METROPOLITAN AIRPORT | 33.94225 | -81.11802 | 68.3 | 1942-04-24 |
| Jacksonville, FL | `USW00013889` | JACKSONVILLE INTERNATIONAL AIRPORT | 30.49529 | -81.69374 | 7.2 | 1938-04-01 |
| Orlando, FL | `USW00012815` | ORLANDO INTERNATIONAL AIRPORT | 28.41822 | -81.32413 | 27.1 | 1952-05-16 |
| Raleigh, NC | `USW00013722` | RALEIGH DURHAM INTERNATIONAL AIRPORT | 35.89227 | -78.78194 | 120.5 | 1944-05-18 |

The registry is stored in `config/stations.json`. The application validates the selected station against this file and uses its metadata in retrieval, validation, and report labeling.

</details>

<details open>
<summary><strong>3.4 Date Range and Station Validation</strong></summary>

The user may request a configurable historical date range. The application validates that:

- Dates use the expected input format and represent valid calendar dates.
- The end date is the same as or later than the start date.
- Neither date is in the future.
- The selected station exists in the approved registry.
- The requested range does not begin before the station's known record start.
- The requested range is not beyond the current date.

There is no arbitrary ten-year maximum. Longer periods are handled through annual retrieval batches. Missing weather observations are data-quality conditions, not invalid date ranges.

</details>

<details open>
<summary><strong>3.5 Annual Retrieval Batching</strong></summary>

The application retrieves data in one calendar-year batch per request. The first and last batches are clipped to the user's requested start and end dates. A request for multiple years therefore produces one request per applicable calendar year, unless a batch must be subdivided because of a response-size or service constraint.

For each batch, the application displays progress, including the batch number and year or date range.

The selected service does not establish a universal maximum date range or response-size limit for this use case. The application does not impose an unsupported historical limit. If a yearly response is too large or cannot be processed reliably, the client automatically subdivides that range into smaller consecutive intervals.

The application does not assume a pagination mechanism for this endpoint. Subdivision is the fallback for a batch that is too large or otherwise unusable.

</details>

<details>
<summary><strong>Retrieval workflow diagram</strong></summary>

The retrieval component checks cache coverage, retrieves missing or refreshed date ranges in annual batches, retries eligible failures, and presents the user with recovery choices if ranges remain unsuccessful.

```mermaid
flowchart TD
    A["Validated station and date range"] --> B["Run NCEI preflight"]
    B --> C["Inspect cache coverage"]
    C --> D["Identify missing or refresh ranges"]
    D --> E["Retrieve annual batch"]
    E --> F["Validate HTTP response and JSON"]
    F --> G{"Batch successful?"}
    G -->|Yes| H["Record observations and cache metadata"]
    G -->|No| I["Retry transient failure"]
    I --> J{"Attempts remain?"}
    J -->|Yes| E
    J -->|No| K["Record failed range"]
    H --> L{"More ranges?"}
    K --> L
    L -->|Yes| E
    L -->|No| M{"Any failed ranges?"}
    M -->|No| N["Continue to normalization"]
    M -->|Yes| O{"User selection"}
    O -->|Retry failed ranges| E
    O -->|Generate partial report| P["Mark coverage partial"]
    O -->|Cancel| Q["End run without report"]
    P --> N
```

</details>

<details open>
<summary><strong>3.6 Preflight Checks</strong></summary>

Before full retrieval, the application performs a lightweight preflight request. It checks endpoint connectivity, expected dataset and response format availability, selected station configuration, required measurement configuration, and basic request/response validity.

A failed preflight stops the run before full retrieval. Preflight does not download the entire requested historical period.

</details>

<details open>
<summary><strong>3.7 Timeouts, Retries, and HTTP Error Handling</strong></summary>

| Setting | Approved behavior |
|---|---|
| Connection timeout | 10 seconds |
| Response/read timeout | 60 seconds |
| Total attempts | 3 attempts: initial request plus 2 retries |
| Retry delays | 2 seconds, then 5 seconds |
| HTTP 429 | Honor `Retry-After` when supplied |
| Retryable conditions | Transient connection failures, timeouts, HTTP 429, and HTTP 5xx responses |
| Non-retryable conditions | Invalid request parameters and other non-transient client errors |

The application uses HTTPS with normal certificate verification enabled. It does not disable certificate validation to work around connectivity problems.

A request that fails after the permitted attempts is recorded as a failed batch. The application continues with other annual batches rather than abandoning the entire retrieval sequence immediately.

</details>

<details>
<summary><strong>3.8 Response Validation and Retrieval Outcomes</strong></summary>

A successful HTTP status alone does not establish that usable observations were returned. The client checks that the response is valid JSON and has the expected structure.

| Response condition | Retrieval interpretation |
|---|---|
| Valid JSON containing observations | Successful retrieval for that batch |
| Valid empty response | Successful service response with no observations; record a data-availability warning |
| Valid records with missing measurements | Successful retrieval; missing observations are data gaps |
| Malformed JSON or unusable structure | Invalid response; retry when appropriate, then record failure |
| Network, timeout, rate-limit, or server failure after retries | Failed retrieval batch |
| Valid response containing unexpected or invalid observation values | Retrieval succeeded; record data-validation issues separately |

Missing weather observations must never be confused with a failed API request.

</details>

<details open>
<summary><strong>3.9 Failed-Batch Resolution</strong></summary>

If one or more annual or subdivided requests fail after retries, the application continues retrieving the remaining batches. After the retrieval pass, it summarizes successful and failed ranges, including the reason for each failure.

The user may select:

1. **Retry failed ranges:** Retry only unsuccessful ranges using the same bounded retry policy.
2. **Generate a partial report:** Continue with successfully retrieved data only. The workbook is clearly labeled **PARTIAL**, and failed date ranges are identified in the Data Quality and Run Information worksheets.
3. **Cancel report generation:** Stop without generating a workbook.

A partial report must never imply that the full requested period was retrieved. Failed ranges are not marked as complete in the cache. Successfully retrieved ranges may still be retained.

</details>

## 4. Normalization, Validation, and Duplicate Processing

<details open>
<summary><strong>4.1 Processing Sequence</strong></summary>

Source records are preserved before normalization. Normalization and validation occur before analytical calculations. Duplicate handling is applied after source attributes and measurement values have been interpreted.

```mermaid
flowchart TD
    A["Raw NCEI Response"] --> B["Preserve Source Records and Attributes"]
    B --> C["Normalize Dates, Values, and Flags"]
    C --> D["Validate Station, Dates, and Measurements"]
    D --> E["Evaluate Measurement Quality"]
    E --> F["Detect Duplicate Groups"]
    F --> G{"User Duplicate Policy"}
    G -->|Standard| H["Collapse Identical Groups"]
    G -->|Strict| I["Exclude All Flagged Groups"]
    H --> J["Exclude Conflicting Measurement Groups"]
    I --> K["Determine Measurement Eligibility"]
    J --> K
    K --> L["Calculate Coverage and Quality Counts"]
    L --> M["Eligible Analytical Dataset"]
    L --> N["Data Quality Details"]
```

The normalized observations, analytical observations, and quality details remain distinct so that an excluded observation can still be explained in the report.

</details>

<details open>
<summary><strong>4.2 Normalization</strong></summary>

The normalizer converts source responses into the internal structure defined in `data-dictionary.md`.

Normalization includes:

- Converting observation dates to consistent Python date objects.
- Converting valid measurement values to numeric values.
- Retaining missing measurements as null values (`None` internally).
- Parsing measurement, quality, and source attributes in their correct source positions.
- Retaining station identifiers and source context.
- Identifying trace precipitation.
- Preparing measurement-specific validation and eligibility information.

The normalizer must not interpret an attribute from one source position as if it belonged to another. A source flag and a measurement quality flag have different meanings.

</details>

<details open>
<summary><strong>4.3 Measurement Types, Units, and Attributes</strong></summary>

| Code | Measurement | Requested unit |
|---|---|---|
| `TMAX` | Maximum temperature | Degrees Celsius (°C) |
| `TMIN` | Minimum temperature | Degrees Celsius (°C) |
| `PRCP` | Precipitation | Millimeters (mm) |

The application requests metric units and measurement attributes. It preserves returned attributes for traceability.

Quality treatment:

- Valid measurements with blank quality flags are eligible, subject to other validation and duplicate rules.
- A nonblank quality flag (`QFLAG`) is retained and reported; the affected measurement is excluded from default analytical calculations.
- Missing attributes do not automatically invalidate an otherwise valid measurement. The value is retained and the missing-attribute condition is reported when relevant.
- Measurement flags (`MFLAG`) are preserved and interpreted according to the data dictionary.
- Trace precipitation is retained as a trace observation. The application does not invent a numeric amount.

A source flag `W` identifies the source data as a Weather Bureau Army/Navy (WBAN) or Automated Surface Observing System (ASOS) Summary of the Day record from the NCEI Integrated Surface Database. A `W` in the source-flag position is not a quality failure. The same character in a different attribute position must be interpreted according to that attribute's definition.

</details>

<details open>
<summary><strong>4.4 Validation Rules</strong></summary>

The validator checks station identifier and metadata consistency, observation date validity and requested date boundaries, measurement value format and numeric validity, expected measurement types, attribute structure and source positions, nonblank quality flags, and unexpected, malformed, or out-of-range source records.

Validation is measurement-specific wherever possible. A problem with TMAX does not automatically invalidate TMIN or PRCP for the same station-date. Invalid or unusable measurements are excluded from the affected measurement's analytical calculations and described in quality details.

</details>

<details open>
<summary><strong>4.5 Duplicate Detection and Classification</strong></summary>

Duplicate detection uses the combination of:

- Station identifier.
- Observation date.
- Measurement type.

Duplicate records are classified as:

- **Identical duplicates:** Same measurement value and materially equivalent relevant attributes.
- **Conflicting duplicates:** Different measurement values or materially different relevant attributes that prevent the records from being treated as equivalent.

Records with the same numeric value but materially different attributes are not automatically considered identical.

The application preserves the original records and records the duplicate-group classification and processing action.

</details>

<details open>
<summary><strong>4.6 User-Selectable Duplicate Policy</strong></summary>

When duplicate groups are detected, the application displays the number of identical and conflicting groups before asking the user how to proceed.

The user selects one of the following:

1. **Standard processing (recommended):**
   - Retain one analytical instance of an identical duplicate group.
   - Exclude a conflicting station-date-measurement group from analytical calculations.
   - Preserve original records and record the processing action.
2. **Strict duplicate exclusion:**
   - Exclude every record belonging to a flagged duplicate group, including identical duplicates.
   - Preserve original records and record the exclusions.
3. **Cancel report generation:**
   - Stop the run without generating a report.

A conflicting duplicate affects only the measurement in that duplicate group. It does not automatically invalidate other measurements for the same date.

</details>

<details open>
<summary><strong>4.7 Measurement Eligibility and Traceability</strong></summary>

After validation and duplicate processing, the application determines eligibility independently for TMAX, TMIN, and PRCP.

The analytical dataset contains only eligible measurements for the selected policy. The source and normalized records remain available to explain retained, excluded, missing, flagged, trace, and duplicate observations.

The processing stage produces the counts and detail records needed by the Data Quality worksheet, including missing values, quality-flag exclusions, identical duplicate groups, conflicting duplicate groups, and strict-mode exclusions.

</details>

## 5. Reporting and Calculation Workflow

<details open>
<summary><strong>5.1 Reporting Sequence and User Selections</strong></summary>

After retrieval, normalization, validation, and duplicate processing, the calculations module:

1. Identifies expected calendar dates within the requested range.
2. Determines eligible observations independently for each measurement.
3. Calculates observation counts, missing counts, and coverage.
4. Groups eligible observations into reporting periods.
5. Calculates the approved temperature and precipitation metrics.
6. Produces reporting datasets for the workbook generator.

The user may select one or more summary intervals: weekly, monthly, and annual. All three summary intervals are selected by default. The Daily Observations worksheet is always included, regardless of the summary selections.

</details>

<details open>
<summary><strong>5.2 Reporting Intervals</strong></summary>

| Reporting level | Period definition | Notes |
|---|---|---|
| Daily | Calendar date | Always included in the workbook |
| Weekly | Monday through Sunday | A week crossing a month or year boundary remains one reporting week |
| Monthly | Calendar month | First and last periods may be partial |
| Annual | Calendar year | First and last periods may be partial |

Partial first and last reporting periods include only dates within the user's requested range. Expected-day counts and coverage percentages use the dates inside that requested range, not dates outside it.

</details>

<details open>
<summary><strong>5.3 Calculation Rules</strong></summary>

The calculations follow the approved data dictionary.

**Temperature:**

- Average daily maximum temperature (average of eligible TMAX observations in the reporting period).
- Average daily minimum temperature (average of eligible TMIN observations in the reporting period).
- Highest eligible TMAX in the reporting period.
- Lowest eligible TMIN in the reporting period.

The application does not derive a daily mean temperature by averaging TMAX and TMIN.

**Precipitation:**

- Total eligible precipitation.
- Count of trace-precipitation observations.
- Count of eligible PRCP observations.

Trace precipitation retains the numeric value returned by the service and its trace measurement flag. If the returned numeric value is zero, zero contributes to the numeric sum; the trace count separately identifies the observation. The application does not substitute an estimated trace amount.

**Coverage, calculated separately for TMAX, TMIN, and PRCP:**

- Expected calendar days.
- Eligible observations.
- Missing or ineligible observations.
- Coverage percentage.

Coverage percentage is:

`eligible observations / expected calendar days × 100`

The expected calendar-day count is based on the reporting period's intersection with the requested date range. Retrieval failures are reported separately and are not reclassified as ordinary missing weather observations.

</details>

<details>
<summary><strong>5.4 Charts and Dashboard Indicators</strong></summary>

The Dashboard provides a concise overview of the reporting run. It may include average maximum and minimum temperature trends, precipitation totals across selected reporting periods, measurement coverage indicators, and run status or partial-coverage warnings.

Time-series data should use line or column charts suited to the underlying periods. Charts must have descriptive titles, axis labels, and units. The workbook should not include a chart when the selected reporting data is insufficient to support a meaningful visualization.

</details>

## 6. Cache and Refresh Management

<details open>
<summary><strong>6.1 Cache Purpose and Location</strong></summary>

The application separates data retrieval from report generation by retaining raw source observations in a local cache. The cache reduces repeated network requests and allows the user to generate another report from previously retrieved source data.

Example layout:

```text
data/
└── cache/
    └── USW00003820/
        ├── 2024.json
        ├── 2025.json
        └── refresh_history.jsonl
```

Cache files are local runtime data and are excluded from Git commits. The cache is not an Excel report and is not intended to be manually edited.

</details>

<details open>
<summary><strong>6.2 Cache Metadata and Completeness</strong></summary>

Cache records retain raw source observations and metadata needed to establish what was retrieved, including:

- Data source and dataset.
- Station identifier.
- Date range covered.
- Retrieval timestamp.
- Retrieval or batch status.
- Whether the requested range is complete or partial.
- Refresh operation reference, where applicable.

A cache entry must not be treated as complete merely because a file exists. Completeness is determined from recorded coverage and retrieval status.

A failed request range is not marked as successfully cached. A valid empty response may be recorded as a successful service response with no observations, distinct from a failed request.

</details>

<details open>
<summary><strong>6.3 Incremental Retrieval</strong></summary>

Incremental retrieval is the default behavior. The application compares the requested date range with the cache's recorded coverage and retrieves missing dates or date ranges only.

The cache assessment must identify incomplete or failed ranges. It must not assume that a year is fully covered when only part of that year has been retrieved.

</details>

<details open>
<summary><strong>6.4 Refresh Existing Data</strong></summary>

The user may choose to refresh an existing cached date range. Refresh retrieves the selected range again from NCEI and compares the returned source observations with the cached records.

When differences are found, the application updates the current cache representation while retaining a refresh history that identifies the operation and records the fact that data changed. The original retrieval information must remain recoverable through retained source snapshots or equivalent audit records. Cached observations must never be silently overwritten without recording the refresh operation.

The implementation should use a proportionate audit approach, such as retained retrieval snapshots and a refresh-history file. A full event-sourcing architecture or database is not required.

</details>

<details>
<summary><strong>6.5 Cache and Report Separation</strong></summary>

Cache data is used as an input to processing. Each report run records whether data was retrieved from cache, retrieved from the service, or refreshed. Excel reports are generated as separate output artifacts and are never appended to the cache.

A report can be regenerated with different summary interval selections or duplicate policies without necessarily downloading the same source data again, provided the cache contains complete usable coverage for the requested range.

</details>

## 7. Excel Workbook Generation

<details open>
<summary><strong>7.1 Workbook Technology and Responsibility</strong></summary>

The application uses `openpyxl` to create and format Excel workbooks. Structured processing and calculations are performed with Python standard-library data structures; the application does not use pandas in this Intermediate implementation.

The workbook generator receives prepared daily and summary datasets, data-quality details, and run metadata. It does not independently retrieve source data, reinterpret quality flags, or recalculate measurement eligibility.

</details>

<details open>
<summary><strong>7.2 Workbook Worksheets</strong></summary>

The workbook contains up to seven worksheets:

| Worksheet | Inclusion | Responsibility |
|---|---|---|
| Dashboard | Always | High-level reporting metrics, status, and charts |
| Daily Observations | Always | Normalized daily measurements, attributes, and relevant eligibility information |
| Weekly Summary | If selected | Weekly analytical results |
| Monthly Summary | If selected | Monthly analytical results |
| Annual Summary | If selected | Annual analytical results |
| Data Quality | Always | Missing values, exclusions, duplicate details, warnings, and failed retrieval ranges |
| Run Information | Always | Run parameters, station/source information, cache/retrieval details, and execution status |

The Daily Observations worksheet is always included. Summary worksheets are included only when selected by the user. The Data Quality and Run Information worksheets remain available even when the report contains warnings or partial retrieval coverage.

</details>

<details open>
<summary><strong>7.3 Workbook Formatting</strong></summary>

The workbook should provide:

- Clear worksheet titles and consistent column headings.
- Appropriate date and numeric formats.
- Temperature values labeled in °C and precipitation values in mm.
- Filters on detailed observation worksheets.
- Frozen header rows where appropriate.
- Readable column widths and practical worksheet layouts.
- Clear labels for missing, trace, excluded, or flagged observations.
- Prominent PARTIAL identification when retrieval coverage is incomplete.
- Descriptive chart titles and axis labels.

The Dashboard should provide a useful overview without requiring the user to inspect every worksheet. Data-quality details should remain available for users who need to investigate the underlying observations.

</details>

<details open>
<summary><strong>7.4 Workbook Verification</strong></summary>

Before the application reports a successful report-generation outcome, it verifies that:

- The output file exists at the expected location.
- The workbook can be reopened by the application.
- Required worksheets are present.
- Selected summary worksheets are present.
- Required reporting data and run metadata were written.
- The workbook was saved successfully.

If workbook creation or verification fails, the run must not be reported as successful. A partially written or invalid workbook must not be presented as a completed report.

</details>

## 8. Error Handling, Logging, and Output Management

<details open>
<summary><strong>8.1 Error-Handling Principles</strong></summary>

Errors are handled at the stage where they occur. The application provides understandable user-facing messages and records useful technical detail in the log. Raw Python tracebacks are not the normal user experience, although diagnostic details may be retained in logs for troubleshooting.

A failure in one measurement should not unnecessarily invalidate other eligible measurements. A failed annual retrieval batch should not prevent the application from attempting the remaining batches. A workbook-generation failure must not be presented as a successful report.

</details>

<details open>
<summary><strong>8.2 Run Status Definitions</strong></summary>

The application uses six explicit processing outcomes:

| Status | Meaning |
|---|---|
| **Success** | The requested data coverage was retrieved or satisfied from cache, processing completed, and the complete requested report was generated without reportable data-quality warnings. |
| **Success with Warnings** | The complete requested retrieval coverage was available and a report was generated, but data-quality conditions such as missing observations, quality-flag exclusions, or duplicate handling require attention. |
| **Partial Success** | A report was generated from available data after one or more retrieval ranges remained unsuccessful. The workbook is labeled PARTIAL and identifies the missing retrieval ranges. |
| **Validation Failure** | User input, station configuration, or required validation conditions prevent the application from safely continuing. |
| **Retrieval Failure** | Required data could not be retrieved and the user did not choose to generate a partial report, or no usable data was available to generate the requested report. |
| **Report Generation Failure** | Data processing completed sufficiently to attempt reporting, but workbook creation, saving, or verification failed. |

A user who chooses to cancel during duplicate handling or failed-batch resolution receives a clear **Run cancelled** message. Cancellation is a user-initiated termination, not a successful report status.

The application displays the final status and records it in the log and, when a workbook exists, in the Run Information worksheet.

</details>

<details open>
<summary><strong>8.3 Logging</strong></summary>

The application uses Python's built-in `logging` module and writes to a local application log under `logs/`.

Log events include application startup and shutdown, run identifier, selected station and requested date range, reporting interval and duplicate-policy selections, preflight result, cache coverage and refresh operations, retrieval batch start/completion/retry/failure, record counts, response validation, normalization and validation findings, duplicate-group counts and policy, calculation completion, workbook generation and verification, and final run status.

Logs should not reproduce large raw API responses unnecessarily. They must not contain credentials or other secrets.

The log uses rotation and retention controls so repeated runs do not cause unbounded log growth. Exact file-size and backup-retention settings will be implemented as configuration constants and verified during testing.

</details>

<details open>
<summary><strong>8.4 Output Naming and Overwrite Protection</strong></summary>

Each report run creates a new workbook by default. The proposed filename convention is:

`weather_report_<station_id>_<start_date>_<end_date>_<run_id>.xlsx`

Example:

`weather_report_USW00003820_20150101_20241231_a1b2c3.xlsx`

The run identifier makes each report distinguishable and helps prevent accidental overwriting.

The application may offer an explicit overwrite option when a target filename already exists. It must explain which file will be replaced and obtain user confirmation before overwriting. No file is silently overwritten. Reports are not appended to existing workbooks.

</details>

<details>
<summary><strong>8.5 User-Facing Progress and Decisions</strong></summary>

The guided CLI displays progress at meaningful stages, including preflight, cache assessment, annual retrieval batches, retry activity, duplicate review, calculations, and workbook creation.

The user is asked to make a decision only when it materially changes processing, such as choosing a duplicate policy, deciding how to handle failed retrieval ranges, or confirming an overwrite. Routine technical operations proceed using the approved defaults.

</details>

## 9. Test Strategy and Acceptance Criteria

<details open>
<summary><strong>9.1 Testing Objectives and Levels</strong></summary>

Testing verifies that the application retrieves expected NCEI observations; correctly normalizes source records and attributes; applies station, date, measurement, and quality validation; detects and processes duplicate groups; calculates reporting metrics and coverage accurately; uses and refreshes cached data safely; generates a valid Excel workbook; and reports warnings, partial retrievals, and failures clearly.

Testing is layered:

| Test level | Purpose |
|---|---|
| Unit testing | Verify individual functions and modules independently |
| Integration testing | Verify interactions between application components |
| Live-service testing | Verify controlled requests to the NCEI endpoint |
| Data-quality testing | Verify missing, flagged, trace, malformed, and duplicate observations |
| Workbook testing | Verify workbook structure, values, formatting, and charts |
| End-to-end testing | Verify a complete guided reporting workflow |

Automated tests use the Python standard-library `unittest` framework. This avoids adding a separate test-framework dependency to the minimal runtime package set.

</details>

<details open>
<summary><strong>9.2 Unit and Synthetic Fixture Testing</strong></summary>

Synthetic fixtures are used to test conditions that may not appear in a limited live-service sample.

Test scenarios include:

- Complete daily records.
- Missing TMAX, TMIN, or PRCP independently.
- Nonblank quality flags and missing attributes.
- Trace precipitation.
- Identical and conflicting duplicate groups.
- Same numeric value with materially different attributes.
- Multiple quality conditions on one measurement.
- Partial first and last reporting weeks.
- Weeks crossing month and year boundaries.
- Leap-year dates.
- Empty service responses.
- Malformed JSON and unexpected response structures.
- Failed and retried annual batches.
- Partial cache coverage.
- Cache refresh where source values have changed.
- Workbook save and verification failures.

</details>

<details open>
<summary><strong>9.3 Integration and Live-Service Testing</strong></summary>

Integration tests verify that normalized records, validation outcomes, duplicate decisions, calculation results, cache entries, and workbook datasets are passed correctly between modules.

Live NCEI tests are limited to controlled requests. Routine unit tests use synthetic fixtures and must not depend on the external service being available. Live tests verify connectivity, expected response structure, selected station configuration, and availability of required measurements.

The completed station-coverage validation for 2015–2024 provides a baseline for the selected station set. That validation returned 3,653 records per station and demonstrated 99.98% combined complete-day coverage across the eight stations for TMAX, TMIN, and PRCP. Augusta contained six station-days with at least one missing requested measurement; those gaps are expected data conditions, not retrieval failures.

</details>

<details open>
<summary><strong>9.4 Workbook Verification Tests</strong></summary>

Automated workbook checks verify:

- Workbook file creation and successful reopening.
- Required always-present worksheets.
- Conditional presence of selected summary worksheets.
- Correct station and date-range metadata.
- Correct daily observation values and attributes.
- Correct summary calculations and coverage values.
- Correct PARTIAL labeling and failed-range details when applicable.
- Correct data-quality and duplicate explanations.
- Appropriate report naming and overwrite protection.

</details>

<details open>
<summary><strong>9.5 Acceptance Criteria</strong></summary>

| ID | Acceptance check | Expected result |
|---|---|---|
| AC-01 | User selects an approved station | Correct station ID and metadata are used |
| AC-02 | User enters a valid date range | Dates are accepted and used in retrieval |
| AC-03 | User enters invalid dates or an unsupported station | Application explains the issue and prevents invalid retrieval |
| AC-04 | Preflight executes | Endpoint and request configuration are checked before full retrieval |
| AC-05 | Annual retrieval runs | Requests are issued by calendar year, with first/last ranges clipped |
| AC-06 | A transient request fails | Bounded retry policy is applied |
| AC-07 | A retrieval batch remains failed | Other batches continue; user receives retry/partial/cancel choices |
| AC-08 | Partial report is selected | Workbook is clearly labeled PARTIAL and identifies failed ranges |
| AC-09 | Valid response contains missing measurements | Retrieval is successful; missing values remain null and are reported |
| AC-10 | Source attributes are normalized | Attribute positions and meanings are preserved |
| AC-11 | A nonblank quality flag occurs | Affected measurement is retained in source data, flagged, and excluded from default analysis |
| AC-12 | Trace precipitation occurs | Trace is identified; no amount is invented |
| AC-13 | Identical duplicate groups occur | Standard mode retains one analytical instance and records the group |
| AC-14 | Conflicting duplicate groups occur | Standard mode excludes only the affected measurement group |
| AC-15 | Strict duplicate mode is selected | All records in flagged duplicate groups are excluded from analysis |
| AC-16 | Weekly reporting executes | Weeks follow Monday–Sunday |
| AC-17 | A reporting period is partial | Only requested dates count toward expected-day coverage |
| AC-18 | Summary calculations execute | Results match the approved data dictionary |
| AC-19 | Cache contains complete requested dates | Incremental retrieval avoids unnecessary duplicate requests |
| AC-20 | Cache refresh is selected | Refreshed data is compared and refresh history is retained |
| AC-21 | Workbook generation completes | Required worksheets and selected summaries are present |
| AC-22 | Data-quality issues occur | Data Quality worksheet identifies issues and processing actions |
| AC-23 | A report is generated more than once | Each run receives a unique filename by default |
| AC-24 | An overwrite is requested | Existing file is replaced only after explicit confirmation |
| AC-25 | Workbook generation or verification fails | Report Generation Failure is displayed; success is not claimed |
| AC-26 | Application completes | Correct final status is displayed and logged |

</details>

<details>
<summary><strong>9.6 Test Evidence</strong></summary>

Test evidence may include automated test execution results, synthetic fixture records and expected outcomes, expected-versus-actual calculation comparisons, cache and refresh verification results, controlled live NCEI request results, workbook inspection results, and screenshots of generated workbook and CLI execution.

A separate test-results document may be created if the volume of evidence warrants it. Test evidence should be concise and tied to the acceptance criteria.

</details>

## 10. Dependencies, Environment, and Security

<details open>
<summary><strong>10.1 Development Environment</strong></summary>

The implementation environment is Windows with Python 3.11.2 and Visual Studio Code (VS Code). The application is developed and executed locally from the project directory.

The design should remain compatible with Python 3.11.2. Compatibility with later Python versions should be verified rather than assumed.

</details>

<details open>
<summary><strong>10.2 External Dependencies</strong></summary>

The approved external runtime dependencies are intentionally limited:

| Package | Purpose |
|---|---|
| `requests` | HTTPS communication with the NCEI Access Data Service |
| `openpyxl` | Excel workbook creation, formatting, and verification |

Other functions use the Python standard library, including:

- `datetime` for date handling.
- `pathlib` for filesystem paths.
- `logging` for application logs and rotation.
- `json` for configuration, source response, and cache handling.
- `time` for retry delays.
- `uuid` for unique run identifiers.
- `unittest` for automated testing.

The application does not use pandas, pytest, or a separate reporting framework in this Intermediate implementation. Dependency versions will be recorded in `requirements.txt` after installation and compatibility verification.

</details>

<details open>
<summary><strong>10.3 Security and Local Data Handling</strong></summary>

The application uses publicly accessible historical weather observations and does not require user credentials or an API token.

Security and repository-handling controls:

- Use HTTPS for external requests.
- Retain normal TLS certificate verification.
- Do not hardcode credentials or secrets.
- Do not create unnecessary credential files.
- Exclude local cache, logs, generated reports, and environment-specific files from Git.
- Commit only source code, documentation, configuration intended for distribution, and selected synthetic sample/test data.
- Do not commit live cache contents or generated workbooks by default.

The `.gitignore` file must cover runtime cache files, logs, output workbooks, Python bytecode, and local environment files.

</details>

## 11. Implementation Sequence

<details open>
<summary><strong>11.1 Development Milestones</strong></summary>

Implementation proceeds in functional increments. Each increment is tested before dependent functionality is added.

| Milestone | Work | Expected result |
|---|---|---|
| 1 | Project configuration, station JSON, dependencies, and ignore rules | Application environment and fixed station registry are ready |
| 2 | Guided CLI and input validation | User can select a station, date range, and report options |
| 3 | NCEI client, preflight, annual batching, retries, and response checks | Application can retrieve and classify live data |
| 4 | Cache assessment, incremental retrieval, and refresh history | Repeated runs reuse data and refreshes remain traceable |
| 5 | Normalization and measurement validation | Source observations are represented consistently |
| 6 | Duplicate detection and user-selected policy | Standard, strict, and cancel choices operate correctly |
| 7 | Coverage and reporting calculations | Daily, weekly, monthly, and annual datasets are produced |
| 8 | Excel workbook generation and verification | Formatted workbook is generated and checked |
| 9 | Logging, failure handling, and end-to-end integration | Run outcomes and processing events are traceable |
| 10 | Acceptance testing, user guide, and delivery review | Project is ready for GitHub publication |

The order may be adjusted when implementation dependencies make a different sequence more efficient, but the approved behavior and acceptance criteria remain unchanged.

</details>

<details>
<summary><strong>11.2 Implementation Practices</strong></summary>

- Build functional components in coherent increments rather than creating unnecessary placeholder documentation.
- Test each component with synthetic data before relying on live service responses.
- Use controlled live-service requests for integration verification.
- Keep implementation aligned with this design and the data dictionary.
- Update documentation when implementation reveals a material change or clarification is required.
- Do not add libraries or architectural layers without a demonstrated requirement.
- Preserve the agreed Intermediate scope.

</details>

## 12. Approved Design Decisions and Scope Boundaries

<details open>
<summary><strong>12.1 Approved Decisions</strong></summary>

The following decisions were reviewed and approved for this Version 1.0 design.

| ID | Area | Approved decision |
|---|---|---|
| D-01 | Architecture | Modular architecture with separate components and defined responsibilities |
| D-02 | Configuration | JSON configuration, including the approved station registry |
| D-03 | Retrieval batching | Annual requests, with first and last batches clipped to the requested date range |
| D-04 | Retrieval failures | Continue other batches, then let the user retry failed ranges, generate a labeled partial report, or cancel |
| D-05 | Response validation | Distinguish retrieval success/failure from data-quality conditions |
| D-06 | Cache | Local cache with incremental retrieval and auditable refresh history |
| D-07 | Duplicate handling | User-selectable standard, strict, or cancel policy |
| D-08 | Quality flags | Preserve attributes, flag nonblank quality flags, and exclude affected measurements from default calculations |
| D-09 | Reporting intervals | User may select one or more summary intervals; all are selected by default; daily observations are always included |
| D-10 | Workbook | One multi-sheet workbook with conditional summary sheets |
| D-11 | Output management | Unique workbook per run; overwrite only after explicit confirmation |
| D-12 | Logging | Local file-based logging with rotation and retention controls |
| D-13 | Security | Local-first handling; exclude cache, logs, outputs, and local environment files from source control; selected synthetic fixtures may be committed |
| D-14 | Station/date validation | Fixed approved station list and full date/station validation |
| D-15 | Preflight and large requests | Preflight before full retrieval; subdivide oversized annual requests when needed |
| D-16 | User interface | Guided interactive command-line workflow |
| D-17 | Run outcomes | Six explicit statuses: Success, Success with Warnings, Partial Success, Validation Failure, Retrieval Failure, and Report Generation Failure |
| D-18 | Testing | Layered automated tests, synthetic fixtures, workbook checks, integration tests, and controlled live-service tests |
| D-19 | Dependencies | Minimal external dependencies: `requests` and `openpyxl`; standard library for other functions and testing |
| D-20 | Documentation | Complete project documentation supported by architecture, retrieval/process, and normalization/validation diagrams |

</details>

<details open>
<summary><strong>12.2 Scope Inclusions</strong></summary>

The Intermediate application includes:

- Fixed registry of eight researched Southeast weather stations.
- Configurable historical date ranges.
- NOAA NCEI GHCN-Daily retrieval for TMAX, TMIN, and PRCP.
- Annual retrieval batches, retries, preflight, and failed-range handling.
- Local raw-data cache, incremental retrieval, and refresh audit history.
- Normalization and measurement-specific validation.
- Quality-flag interpretation and trace-precipitation handling.
- Interactive duplicate handling.
- Daily observations and selectable weekly, monthly, and annual summaries.
- Coverage and data-quality reporting.
- Multi-sheet Excel workbook generation.
- Logging, output naming, and explicit overwrite confirmation.
- Automated and controlled live-service testing.

</details>

<details open>
<summary><strong>12.3 Explicit Scope Exclusions</strong></summary>

The following are not part of this Intermediate project:

- pandas or other dataframe frameworks.
- Artificial intelligence, chatbots, or AI-generated analysis.
- Graphical user interface.
- Database or data warehouse.
- Web application, hosted API, or server.
- Automated scheduling or background processing.
- Forecasting, prediction, or live weather.
- Dynamic station discovery or arbitrary station selection.
- Multi-station comparison within a single report run.
- Browser automation.
- User accounts, authentication, or role-based access.
- Complex enterprise deployment or cloud infrastructure.

These exclusions are intentional. They preserve a clear Intermediate-level deliverable while leaving room for a separate Advanced project to evaluate additional analytical libraries, richer interfaces, AI-assisted capabilities, and integration patterns.

</details>

<details>
<summary><strong>12.4 Future Advanced-Level Opportunities — Informational Only</strong></summary>

The following ideas may inform a separate Advanced project. They are not requirements, commitments, or implementation tasks for this project:

- pandas for more sophisticated data transformation and analytical workflows.
- A graphical user interface for report configuration and exploration.
- AI-assisted question answering or an analytical bot over curated weather datasets.
- Expanded data visualization and interactive filtering.
- More sophisticated data storage, integration, and workflow orchestration.
- Additional automated quality, governance, and model-output controls if AI functionality is introduced.

Any future Advanced design should reassess architecture, dependencies, data governance, privacy, security, testing, and operational needs independently. The Intermediate implementation should not be expanded to accommodate these future possibilities.

</details>

## 13. Document Completion Criteria and Revision History

<details open>
<summary><strong>13.1 Completion Criteria</strong></summary>

This technical design is approved for implementation because:

- The application architecture and module responsibilities are defined.
- The data source, endpoint, parameters, and annual retrieval strategy are specified.
- The station registry and date-validation approach are established.
- Normalization, quality, and duplicate-processing behavior is defined.
- Reporting intervals, calculations, and workbook structure are established.
- Cache and refresh behavior is specified.
- Retrieval failure handling, run statuses, logging, and output protection are defined.
- Testing levels and acceptance criteria are documented.
- Dependencies, security controls, and scope boundaries are approved.

Implementation may proceed against this design and the companion `requirements.md`, `data-dictionary.md`, and `station-research.md` documents. If implementation demonstrates that a material design change is necessary, the change should be documented and reconciled with the affected companion documents.

</details>

<details open>
<summary><strong>13.2 Revision History</strong></summary>

| Version | Status | Description |
|---|---|---|
| 0.1 | Draft — Design Review | Initial architecture and technical design prepared for review |
| 1.0 | Final — Approved for Implementation | Incorporated the approved technical decisions, retrieval and cache behavior, duplicate and quality rules, reporting workflow, testing approach, security boundaries, scope exclusions, and collapsible document structure |

</details>

---

**Document Version:** 1.0  
**Document Status:** Final — Approved for Implementation  
**Next Activity:** Begin implementation in accordance with the approved milestones.