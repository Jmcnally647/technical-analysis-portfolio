
import csv
from pathlib import Path

# Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate the inventory CSV file
INPUT_FILE = PROJECT_DIR / "data" / "enterprise_application_inventory.csv"

# Define the processed output file
OUTPUT_FILE = PROJECT_DIR / "output" / "processed_application_inventory.csv"

# Define the summary report output file
REPORT_FILE = PROJECT_DIR / "output" / "inventory_summary_report.txt"

# Read the inventory data
with open(INPUT_FILE, mode="r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    applications = list(reader)

# Display the results
print("Enterprise Application Inventory Processor")
print("-------------------------------------------")
print(f"Records loaded: {len(applications)}")
print(f"First application: {applications[0]['ApplicationName']}")

print("\nApplication inventory preview:")
for application in applications[:5]:
    print(application["ApplicationID"], "-", application["ApplicationName"])

# Count applications by business unit
business_unit_counts = {}

for application in applications:
    business_unit = application["BusinessUnit"]

    if business_unit in business_unit_counts:
        business_unit_counts[business_unit] += 1
    else:
        business_unit_counts[business_unit] = 1

# Display the results
print("\nApplications by Business Unit:")
print("--------------------------------")

for unit, count in sorted(business_unit_counts.items()):
    print(f"{unit}: {count}")


# Count applications by environment
environment_counts = {}

for application in applications:
    environment = application["Environment"]

    if environment in environment_counts:
        environment_counts[environment] += 1
    else:
        environment_counts[environment] = 1

# Display the results
print("\nApplications by Environment:")
print("--------------------------------")

for environment, count in sorted(environment_counts.items()):
    print(f"{environment}: {count}")

# Count applications by criticality
criticality_counts = {}

for application in applications:
    criticality = application["Criticality"]

    if criticality in criticality_counts:
        criticality_counts[criticality] += 1
    else:
        criticality_counts[criticality] = 1

# Display the results
print("\nApplications by Criticality:")
print("--------------------------------")

for criticality, count in sorted(criticality_counts.items()):
    print(f"{criticality}: {count}")

# Count applications by status
status_counts = {}

for application in applications:
    status = application["Status"]

    if status in status_counts:
        status_counts[status] += 1
    else:
        status_counts[status] = 1

# Display the results
print("\nApplications by Status:")
print("--------------------------------")

for status, count in sorted(status_counts.items()):
    print(f"{status}: {count}")

# Check for missing values
required_fields = [
    "ApplicationID",
    "ApplicationName",
    "BusinessUnit",
    "Environment",
    "Status",
    "Criticality",
    "ApplicationOwner", 
    "LastReviewed"
]

missing_value_count = 0

for application in applications:
    for field in required_fields:
        if not application[field].strip():
            missing_value_count += 1
            print(
                f"Missing value: {field} "
                f"in application {application['ApplicationID']}"
            )

# Display validation results
print("\nData Validation Results:")
print("--------------------------------")
print(f"Missing values found: {missing_value_count}")

# Check for duplicate application IDs
seen_ids = set()
duplicate_ids = set()

for application in applications:
    application_id = application["ApplicationID"]

    if application_id in seen_ids:
        duplicate_ids.add(application_id)
    else:
        seen_ids.add(application_id)

# Display validation results
print("\nDuplicate ID Validation:")
print("--------------------------------")

if duplicate_ids:
    for application_id in sorted(duplicate_ids):
        print(f"Duplicate Application ID: {application_id}")
else:
    print("No duplicate Application IDs found.")

print(f"Duplicate IDs found: {len(duplicate_ids)}")

# Validate approved criticality values
valid_criticality = {"Critical", "High", "Medium", "Low"}

invalid_criticality = set()

for application in applications:
    criticality = application["Criticality"]

    if criticality.strip() and criticality.strip() not in valid_criticality:
        invalid_criticality.add(criticality.strip())

# Display validation results
print("\nCriticality Validation:")
print("--------------------------------")

if invalid_criticality:
    for value in sorted(invalid_criticality):
        print(f"Invalid Criticality value: {value}")
else:
    print("All Criticality values are valid.")

print(f"Invalid Criticality values found: {len(invalid_criticality)}")

# Validate approved environment values
valid_environments = {"Production", "Development", "Test", "Staging"}

invalid_environments = set()

for application in applications:
    environment = application["Environment"]

    if environment not in valid_environments:
        invalid_environments.add(environment)

print("\nEnvironment Validation:")
print("--------------------------------")

if invalid_environments:
    for value in sorted(invalid_environments):
        print(f"Invalid Environment value: {value}")
else:
    print("All Environment values are valid.")

print(f"Invalid Environment values found: {len(invalid_environments)}")


# Validate approved status values
valid_statuses = {"Active", "Under Review", "Retired"}

invalid_statuses = set()

for application in applications:
    status = application["Status"]

    if status not in valid_statuses:
        invalid_statuses.add(status)

print("\nStatus Validation:")
print("--------------------------------")

if invalid_statuses:
    for value in sorted(invalid_statuses):
        print(f"Invalid Status value: {value}")
else:
    print("All Status values are valid.")

print(f"Invalid Status values found: {len(invalid_statuses)}")

# Generate processed CSV output
with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=applications[0].keys())

    writer.writeheader()
    writer.writerows(applications)

print("\nOutput Generation:")
print("--------------------------------")
print(f"Processed inventory saved to: {OUTPUT_FILE}")
print(f"Records written: {len(applications)}")

# Generate inventory summary report
with open(REPORT_FILE, mode="w", encoding="utf-8") as file:

    file.write("ENTERPRISE APPLICATION INVENTORY SUMMARY\n")
    file.write("========================================\n\n")

    file.write(f"Total applications processed: {len(applications)}\n\n")

    file.write("APPLICATIONS BY BUSINESS UNIT\n")
    file.write("----------------------------------------\n")
    for unit, count in sorted(business_unit_counts.items()):
        file.write(f"{unit}: {count}\n")

    file.write("\nAPPLICATIONS BY ENVIRONMENT\n")
    file.write("----------------------------------------\n")
    for environment, count in sorted(environment_counts.items()):
        file.write(f"{environment}: {count}\n")

    file.write("\nAPPLICATIONS BY CRITICALITY\n")
    file.write("----------------------------------------\n")
    for criticality, count in sorted(criticality_counts.items()):
        file.write(f"{criticality}: {count}\n")

    file.write("\nAPPLICATIONS BY STATUS\n")
    file.write("----------------------------------------\n")
    for status, count in sorted(status_counts.items()):
        file.write(f"{status}: {count}\n")

    file.write("\nDATA VALIDATION RESULTS\n")
    file.write("----------------------------------------\n")
    file.write(f"Missing values found: {missing_value_count}\n")
    file.write(f"Duplicate IDs found: {len(duplicate_ids)}\n")
    file.write(f"Invalid Criticality values: {len(invalid_criticality)}\n")
    file.write(f"Invalid Environment values: {len(invalid_environments)}\n")
    file.write(f"Invalid Status values: {len(invalid_statuses)}\n")

print("\nSummary Report Generation:")
print("--------------------------------")
print(f"Summary report saved to: {REPORT_FILE}")