
import csv
import json
from pathlib import Path

file_path = Path("winequality-red.csv")

required_columns = [
    "fixed acidity",
    "volatile acidity",
    "citric acid",
    "residual sugar",
    "chlorides",
    "free sulfur dioxide",
    "total sulfur dioxide",
    "density",
    "pH",
    "sulphates",
    "alcohol",
    "quality"
]

numeric_columns = required_columns.copy()


def validate_row(row):
    for column in numeric_columns:
        value = row[column].strip()

        if value == "":
            return False, f"Missing value in {column}"

        try:
            float(value)
        except ValueError:
            return False, f"Non-numeric value in {column}"

    quality = float(row["quality"])

    if not quality.is_integer():
        return False, "Quality must be an integer"

    if not 0 <= quality <= 10:
        return False, "Quality must be between 0 and 10"

    return True, "Valid"


# Check required columns
with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")

    actual_columns = reader.fieldnames

    missing_columns = [
        column for column in required_columns
        if column not in actual_columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
    else:
        print("All required columns are available.")


# Test the validation function
test_row = {
    "fixed acidity": "7.4",
    "volatile acidity": "0.7",
    "citric acid": "0",
    "residual sugar": "1.9",
    "chlorides": "0.076",
    "free sulfur dioxide": "11",
    "total sulfur dioxide": "34",
    "density": "0.9978",
    "pH": "3.51",
    "sulphates": "0.56",
    "alcohol": "9.4",
    "quality": "5"
}
# Test an invalid row
invalid_row = test_row.copy()
invalid_row["quality"] = "12"

is_valid, reason = validate_row(invalid_row)

print("\nInvalid row test:")
print("Is valid:", is_valid)
print("Reason:", reason)
is_valid, reason = validate_row(test_row)

print("\nValidation test:")
print("Is valid:", is_valid)
print("Reason:", reason)

valid_records = []
rejected_records = []

with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")

    for row in reader:
        is_valid, reason = validate_row(row)

        if is_valid:
            valid_records.append(row)
        else:
            rejected_row = row.copy()
            rejected_row["rejection_reason"] = reason
            rejected_records.append(rejected_row)

print("\n===== VALIDATION SUMMARY =====")
print("Processed records:", len(valid_records) + len(rejected_records))
print("Accepted records:", len(valid_records))
print("Rejected records:", len(rejected_records))
# Export valid records to JSON
with open("valid_records.json", "w", encoding="utf-8") as file:
    json.dump(valid_records, file, indent=4)

print("\nValid records exported successfully.")
# Export rejected records to CSV
rejected_file = Path("rejected_rows.csv")

fieldnames = required_columns + ["rejection_reason"]

with rejected_file.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames,
        delimiter=";"
    )

    writer.writeheader()
    writer.writerows(rejected_records)

print("Rejected records exported successfully.")
# Automated validation tests

test_cases = [
    ("Missing value", "alcohol", ""),
    ("Non-numeric value", "pH", "abc"),
    ("Invalid quality", "quality", "15")
]

print("\n===== AUTOMATED TESTS =====")

for test_name, column, bad_value in test_cases:
    test_data = test_row.copy()
    test_data[column] = bad_value

    is_valid, reason = validate_row(test_data)

    print(test_name, ":", is_valid, "-", reason)