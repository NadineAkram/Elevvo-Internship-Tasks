# Task 5: CSV Data Validator and JSON Exporter

## Project Description
A Python command-line application that validates Wine Quality dataset records, separates valid and rejected rows, and exports the results into JSON and CSV files.

## Features
- Reads CSV files using a semicolon (`;`) delimiter.
- Checks required column names.
- Detects missing and non-numeric values.
- Validates that quality is an integer between 0 and 10.
- Separates valid and rejected records.
- Exports valid records to `valid_records.json`.
- Exports rejected records to `rejected_rows.csv` with rejection reasons.
- Displays processed, accepted, and rejected record counts.
- Includes automated validation tests.

## Project Structure
```text
Task_5_CSV_Data_Validator/
├── main.py
├── winequality-red.csv
├── valid_records.json
├── rejected_rows.csv
└── README.md
```

## Technologies
- Python 3
- CSV
- JSON
- pathlib

## How to Run
1. Make sure Python is installed.
2. Place `winequality-red.csv` in the project folder.
3. Open the terminal in the project directory.
4. Run:

```bash
python main.py
```

## Dataset Credit
Dataset: Wine Quality (Red Wine)  
Source: UCI Machine Learning Repository  
https://archive.ics.uci.edu/dataset/186/wine+quality

License: CC BY 4.0

## Author
Nadine Akram
