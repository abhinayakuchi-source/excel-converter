# CSV to Excel Converter

## Overview

This project converts CSV files into Excel (.xlsx) format while performing basic data cleaning and normalization. It is built using Python, Pandas, and OpenPyXL.

## Features

* Read data from CSV files
* Handle missing values
* Normalize column names
* Parse date columns automatically
* Export data to Excel (.xlsx)
* Command-line interface (CLI) support
* Logging and error handling

## Technologies Used

* Python
* Pandas
* OpenPyXL
* Argparse
* Logging

## Project Structure

csv_to_excel_converter/

├── converter.py

├── sample.csv

├── requirements.txt

├── README.md

└── converter.log

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/Syntexchub_Project_Name.git
cd Syntexchub_Project_Name
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the program using:

```bash
python converter.py -i sample.csv -o output.xlsx
```

### Arguments

| Argument     | Description            |
| ------------ | ---------------------- |
| -i, --input  | Input CSV file path    |
| -o, --output | Output Excel file path |

### Example

```bash
python converter.py -i employees.csv -o employees.xlsx
```

## Sample Input

```csv
name,age,date
Arju,20,2026-06-18
Rahul,,2026-06-17
Priya,21,2026-06-16
```

## Output

The program creates:

* An Excel file (.xlsx)
* A log file (converter.log)

## Error Handling

* Invalid file paths are handled gracefully.
* Errors are logged in converter.log.
* User-friendly messages are displayed in the terminal.

## Future Improvements

* GUI version using Tkinter
* Multiple sheet support
* Advanced data validation
* Custom column mapping

## Author

Abhinaya Kuchi


## License

This project is created for educational and internship purposes.
