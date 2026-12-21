# Southeast Historical Weather Trends

A Python-based data processing and automated reporting application that retrieves historical daily weather observations from NOAA and transforms them into structured Excel reports for analysis.

## Project Overview

Southeast Historical Weather Trends demonstrates an end-to-end data processing workflow using historical weather observations from selected National Oceanic and Atmospheric Administration (NOAA) weather stations across the southeastern United States.

The application retrieves source data, normalizes and validates observations, identifies duplicate records, calculates reporting summaries, and generates a multi-worksheet Excel workbook.

The project emphasizes structured data processing, validation, automation, exception handling, and analytical reporting.

## Key Capabilities

- **NOAA Data Retrieval:** Retrieves historical daily weather observations through the NOAA NCEI Access Data Service.
- **Data Normalization:** Standardizes source observations for consistent downstream processing.
- **Data Validation:** Evaluates observation records and identifies missing or invalid measurements.
- **Duplicate Handling:** Identifies duplicate observations and applies the configured handling policy.
- **Automated Calculations:** Produces daily, weekly, monthly, and annual reporting summaries.
- **Excel Reporting:** Generates a formatted workbook containing six analytical and operational worksheets.
- **Exception Reporting:** Distinguishes errors, warnings, and informational notices.
- **Logging:** Records application activity and processing outcomes.
- **Automated Testing:** Includes unit and workflow tests covering core application components.

## Generated Excel Workbook

Each successful reporting run produces a workbook containing the following worksheets:

| Worksheet | Purpose |
|---|---|
| Overview | Run information, reporting parameters, and processing status |
| Daily Data | Normalized daily weather observations |
| Weekly Summary | Aggregated weekly measurements |
| Monthly Summary | Aggregated monthly measurements |
| Annual Summary | Aggregated annual measurements |
| Exceptions & Data Quality | Processing issues, missing measurements, and informational notices |

Missing source measurements are reported rather than silently treated as valid observations. The application distinguishes data-quality warnings from informational notices and processing errors.

## Technology Stack

- Python 3.11
- NOAA NCEI Access Data Service
- pandas
- openpyxl
- requests
- unittest
- Visual Studio Code

See `requirements.txt` for the project dependencies.

## Project Structure

```text
southeast-historical-weather-trends/
│
├── config/
│   ├── settings.json
│   └── stations.json
│
├── data/
│
├── docs/
│   ├── data-dictionary.md
│   ├── station-research.md
│   ├── technical-design.md
│   └── user-guide.md
│
├── src/
│   └── weather_reporting/
│       ├── calculations.py
│       ├── cli.py
│       ├── config_loader.py
│       ├── duplicate_handler.py
│       ├── excel_report.py
│       ├── logger_config.py
│       ├── main.py
│       ├── noaa_client.py
│       ├── normalizer.py
│       ├── settings_loader.py
│       ├── validator.py
│       └── __init__.py
│
├── tests/
│   ├── test_calculations.py
│   ├── test_cli.py
│   ├── test_configuration.py
│   ├── test_duplicate_handler.py
│   ├── test_excel_report.py
│   ├── test_logger_config.py
│   ├── test_main.py
│   ├── test_noaa_client.py
│   ├── test_normalizer.py
│   ├── test_validator.py
│   └── verify_station_coverage.py
│
├── .gitignore
├── README.md
├── requirements.md
└── requirements.txt
```

## Installation

1. Clone or download the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

4. Review the application settings and approved station definitions in the `config` directory.

Refer to `docs/user-guide.md` for detailed setup and execution instructions.

## Running the Application

From the project root, execute:

```powershell
python -m src.weather_reporting.main
```

The application guides the user through the reporting workflow and generates an Excel workbook in the configured output directory.

## Automated Testing

Run the complete automated test suite from the project root:

```powershell
python -m unittest discover -s tests -v
```

**Latest verified result:** 136 tests passed with zero failures and zero errors.

## Documentation

| Document | Description |
|---|---|
| [User Guide](docs/user-guide.md) | Installation, configuration, execution, and report usage |
| [Technical Design](docs/technical-design.md) | Application architecture and technical implementation |
| [Data Dictionary](docs/data-dictionary.md) | Data fields, definitions, and measurement descriptions |
| [Station Research](docs/station-research.md) | Research supporting the selected weather stations |
| [Requirements](requirements.md) | Project requirements and expected behavior |

## Data Source

Historical weather observations are retrieved from the NOAA National Centers for Environmental Information (NCEI) Access Data Service.

https://www.ncei.noaa.gov/access/services/data/v1

The project uses fictional portfolio scenarios and publicly available weather observations. It is an independent demonstration project and is not affiliated with NOAA.

## Project Status

**Intermediate portfolio project — implementation and acceptance testing complete; documentation in progress.**

This project demonstrates an automated workflow for acquiring, validating, processing, and reporting structured historical data.