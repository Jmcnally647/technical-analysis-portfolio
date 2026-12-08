
import csv
from collections import Counter
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "data" / "enterprise_application_inventory_test.csv"
OUTPUT_FILE = PROJECT_DIR / "output" / "processed_application_inventory.csv"
REPORT_FILE = PROJECT_DIR / "output" / "inventory_summary_report.txt"

# Approved classification values
VALID_CLASSIFICATIONS = {
    "Criticality": {"Critical", "High", "Medium", "Low"},
    "Environment": {"Production", "Development", "Test", "Staging"},
    "Status": {"Active", "Under Review", "Retired"}
}

# Required inventory fields
REQUIRED_FIELDS = [
    "ApplicationID",
    "ApplicationName",
    "BusinessUnit",
    "Environment",
    "Status",
    "Criticality",
    "ApplicationOwner",
    "LastReviewed"
]


def load_inventory(file_path):
    """Load application inventory records from a CSV file."""
    with open(file_path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("The input CSV does not contain column headers.")

        missing_columns = set(REQUIRED_FIELDS) - set(reader.fieldnames)

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {', '.join(sorted(missing_columns))}"
            )

        return list(reader)


def count_by_field(records, field):
    """Count records by a specified field."""
    return Counter(record[field] for record in records)


def validate_required_fields(records):
    """Identify missing values in required fields."""
    return [
        f"Missing value: {field} in application {record['ApplicationID']}"
        for record in records
        for field in REQUIRED_FIELDS
        if not (record.get(field) or "").strip()
    ]


def validate_duplicate_ids(records):
    """Identify duplicate application IDs."""
    seen_ids = set()
    duplicates = set()

    for record in records:
        application_id = record["ApplicationID"]

        if application_id in seen_ids:
            duplicates.add(application_id)
        else:
            seen_ids.add(application_id)

    return duplicates


def validate_classification(records, field, approved_values):
    """Identify unapproved classification values."""
    return {
        (record.get(field) or "").strip()
        for record in records
        if (record.get(field) or "").strip()
        and (record.get(field) or "").strip() not in approved_values
    }


def display_counts(title, counts):
    """Display classification counts."""
    print(f"\nApplications by {title}:")
    print("--------------------------------")

    for value, count in sorted(counts.items()):
        print(f"{value}: {count}")


def display_validation(title, issues, item_label, count_label):
    """Display validation findings."""
    print(f"\n{title}:")
    print("--------------------------------")

    if issues:
        for issue in sorted(issues):
            print(f"{item_label}: {issue}")
    else:
        print(f"No {title.lower()} found.")

    print(f"{count_label}: {len(issues)}")


def display_inventory_preview(applications):
    """Display inventory record count and a sample of records."""
    print("Enterprise Application Inventory Processor")
    print("-------------------------------------------")
    print(f"Records loaded: {len(applications)}")

    if not applications:
        print("No application records found.")
        return

    print(f"First application: {applications[0]['ApplicationName']}")
    print("\nApplication inventory preview:")

    for application in applications[:5]:
        print(
            application["ApplicationID"],
            "-",
            application["ApplicationName"]
        )


def save_processed_inventory(applications, file_path):
    """Save processed inventory records to a CSV file."""
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=applications[0].keys())
        writer.writeheader()
        writer.writerows(applications)

    print("\nOutput Generation:")
    print("--------------------------------")
    print(f"Processed inventory saved to: {file_path}")
    print(f"Records written: {len(applications)}")


def save_summary_report(summaries, validations, file_path):
    """Generate a text report containing inventory and validation results."""
    lines = [
        "ENTERPRISE APPLICATION INVENTORY SUMMARY",
        "========================================",
        "",
        f"Total applications processed: {sum(summaries['Business Unit'].values())}",
        ""
    ]

    for title, counts in summaries.items():
        lines.extend([
            f"APPLICATIONS BY {title.upper()}",
            "----------------------------------------"
        ])

        lines.extend(
            f"{value}: {count}"
            for value, count in sorted(counts.items())
        )
        lines.append("")

    lines.extend([
        "DATA VALIDATION RESULTS",
        "----------------------------------------",
        f"Missing values found: {len(validations['Missing Values'])}",
        f"Duplicate IDs found: {len(validations['Duplicate IDs'])}",
        f"Invalid Criticality values: {len(validations['Criticality'])}",
        f"Invalid Environment values: {len(validations['Environment'])}",
        f"Invalid Status values: {len(validations['Status'])}"
    ])

    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\nSummary Report Generation:")
    print("--------------------------------")
    print(f"Summary report saved to: {file_path}")


def main():
    """Execute the enterprise application inventory processing workflow."""
    try:
        applications = load_inventory(INPUT_FILE)
    except (FileNotFoundError, ValueError) as error:
        print(f"Unable to load inventory: {error}")
        return

    display_inventory_preview(applications)

    if not applications:
        return

    # Calculate classification summaries
    summaries = {
        "Business Unit": count_by_field(applications, "BusinessUnit"),
        "Environment": count_by_field(applications, "Environment"),
        "Criticality": count_by_field(applications, "Criticality"),
        "Status": count_by_field(applications, "Status")
    }

    for title, counts in summaries.items():
        display_counts(title, counts)

    # Execute data validation
    validations = {
        "Missing Values": validate_required_fields(applications),
        "Duplicate IDs": validate_duplicate_ids(applications)
    }

    for field, approved_values in VALID_CLASSIFICATIONS.items():
        validations[field] = validate_classification(
            applications, field, approved_values
        )

    # Display validation results
    display_validation(
        "Missing Value Validation",
        validations["Missing Values"],
        "Finding",
        "Missing values found"
    )

    display_validation(
        "Duplicate ID Validation",
        validations["Duplicate IDs"],
        "Duplicate Application ID",
        "Duplicate IDs found"
    )

    for field in VALID_CLASSIFICATIONS:
        display_validation(
            f"{field} Validation",
            validations[field],
            f"Invalid {field} value",
            f"Invalid {field} values found"
        )

    # Generate output files
    save_processed_inventory(applications, OUTPUT_FILE)
    save_summary_report(summaries, validations, REPORT_FILE)


if __name__ == "__main__":
    main()
