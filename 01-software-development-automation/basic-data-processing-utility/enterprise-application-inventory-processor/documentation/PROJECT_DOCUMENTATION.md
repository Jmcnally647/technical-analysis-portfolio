# Project Documentation
## Enterprise Application Inventory Processor

### 1. Purpose

The Enterprise Application Inventory Processor is a Python utility developed to automate basic processing and validation activities associated with a structured enterprise application inventory.

The utility demonstrates how Python can be used to organize application records, calculate inventory summaries, identify data-quality issues, and generate reusable output files.

### 2. Processing Workflow

The utility follows a straightforward processing sequence:

1. Load the source CSV inventory.
2. Verify that required column headers are present.
3. Load application records into memory.
4. Display an inventory preview.
5. Calculate application counts by selected classification fields.
6. Perform data-quality validation.
7. Generate a processed CSV output.
8. Generate a text-based summary report.

### 3. Input Data

The source dataset is a fictional enterprise application inventory containing 50 application records across approximately 15 business units.

The dataset includes the following fields:

| Field | Description |
|---|---|
| ApplicationID | Unique application identifier |
| ApplicationName | Application name |
| BusinessUnit | Associated organizational unit |
| Environment | Application environment |
| Status | Current application status |
| Criticality | Business criticality classification |
| ApplicationOwner | Responsible application owner |
| LastReviewed | Date of most recent review |

### 4. Data Processing

The utility generates application counts using four classification dimensions:

- Business Unit
- Environment
- Criticality
- Status

These summaries provide a basic view of the application inventory and its distribution across organizational and operational classifications.

### 5. Data Validation

The utility performs several validation checks.

**Required Field Validation**

Identifies application records containing missing values in required inventory fields.

**Duplicate Identifier Validation**

Identifies duplicate ApplicationID values that could compromise inventory record uniqueness.

**Classification Validation**

Compares application classification values against approved lists.

Approved values include:

| Classification | Approved Values |
|---|---|
| Criticality | Critical, High, Medium, Low |
| Environment | Production, Development, Test, Staging |
| Status | Active, Under Review, Retired |

Values outside the approved lists are identified for review.

### 6. Output Generation

The utility generates two output artifacts.

**Processed Application Inventory**

`processed_application_inventory.csv`

Contains the processed application inventory records in CSV format.

**Inventory Summary Report**

`inventory_summary_report.txt`

Contains the total application count, classification summaries, and data-validation finding counts.

### 7. Testing & Verification

Testing was performed using two datasets.

**Clean Dataset**

The original 50-record inventory was processed to verify that the utility could load the data, calculate summaries, complete validation checks, and generate the expected output files.

**Intentionally Modified Test Dataset**

A separate test dataset containing deliberately introduced data-quality issues was used to verify the validation functionality.

The test results were reviewed to confirm that the utility identified the expected findings.

**Independent Verification**

Generated CSV results were opened in Microsoft Excel and compared against the source data.

Filtering and PivotTable analysis were also used to independently review record counts and classification summaries.

### 8. Technical Implementation

The utility uses Python standard libraries:

- `csv` — Reading and writing structured CSV files.
- `collections.Counter` — Calculating classification counts.
- `pathlib.Path` — Managing project paths and output locations.

The implementation separates data loading, counting, validation, display, and output-generation activities into individual functions.

A main execution function coordinates the processing workflow.

### 9. Scope & Limitations

This is a foundational portfolio exercise intended to demonstrate basic structured data processing and automation.

The utility operates on local CSV files and does not connect to live enterprise systems, application databases, or external APIs.

Validation findings are intended to support data review rather than automatically modify or correct source records.

### 10. Project Outcome

The completed utility demonstrates a practical application of Python for enterprise inventory processing.

The project combines structured data handling, reusable processing functions, classification analysis, data-quality validation, output generation, and independent verification.

It provides a foundation for more advanced automation and enterprise data-analysis examples.