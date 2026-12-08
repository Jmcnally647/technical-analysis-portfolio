# Enterprise Application Inventory Processor

**Portfolio Category:** Software Development & Automation  
**Project Level:** Basic  
**Project Type:** Python Utility / Structured Data Processing

## Project Overview

This project demonstrates the development of a Python utility designed to process and validate a fictional enterprise application inventory.

The utility imports structured CSV data, generates application inventory summaries, performs data-quality checks, and produces processed output files and a summary report.

The project simulates a practical enterprise IT scenario in which application inventory information must be organized, analyzed, and validated to support operational visibility and data quality.

## Objectives

- Automate the processing of structured application inventory data.
- Generate summaries across business units and application classifications.
- Identify missing required information and duplicate application identifiers.
- Validate application classification values against approved lists.
- Produce standardized output files and a summary report.

## Tools & Technologies

- Python 3.11
- Visual Studio Code
- Microsoft Excel
- CSV (Comma-Separated Values)
- Python standard libraries: `csv`, `collections`, and `pathlib`

## Dataset

The project uses a fictional enterprise application inventory containing 50 records representing approximately 15 business units.

The dataset includes application identifiers, application names, business units, environments, statuses, criticality classifications, application owners, and review dates.

No proprietary organizational or production data is used.

## Key Functionality

| Capability | Description |
|---|---|
| Data Import | Loads structured application inventory records from CSV |
| Inventory Summaries | Counts applications by business unit, environment, criticality, and status |
| Data Validation | Identifies missing required values and duplicate application IDs |
| Classification Validation | Checks values against approved classification lists |
| Output Generation | Creates a processed CSV file and a text summary report |

## Testing & Verification

The utility was tested using both a clean dataset and an intentionally modified test dataset containing data-quality issues.

Testing confirmed that the utility processed the datasets as expected and identified the validation findings in the test data.

Generated results were independently reviewed using Microsoft Excel, including filtering and PivotTable analysis.

## Project Structure

- `data/` — Source inventory dataset
- `output/` — Generated processed inventory and summary report
- `src/` — Python utility source files

## Project Outcome

This example demonstrates foundational software development and automation skills, structured data processing, data-quality validation, and verification of automated outputs.

It also illustrates how a relatively small Python utility can support practical enterprise data-management activities.