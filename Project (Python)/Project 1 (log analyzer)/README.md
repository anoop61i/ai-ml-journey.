# Project 1: Log and Text Analyzer

## 1. Project Definition

A **Log and Text Analyzer** is a Python-based project that reads log files, extracts useful information, identifies different types of errors, and counts how many times each error occurs.

The main purpose of this project is to make log analysis easier by automatically finding dates, error types, and email addresses using Regular Expressions (Regex).

It also generates a CSV report containing error counts.

## 2. Project Objectives

- Read and analyze log files.
- Extract dates using Regular Expressions.
- Identify different error types.
- Extract email addresses.
- Count errors using `collections.Counter`.
- Save error summaries in a CSV file.
- Handle errors using Exception Handling.
- Record program activities using Logging.
- Test program functions using Pytest.

## 3. Technologies Used

- **Python:** Main programming language.
- **Regular Expressions (Regex):** Extract dates, errors, and emails.
- **Collections (Counter):** Count different error types.
- **CSV:** Save the analysis report.
- **Argparse:** Accept command-line arguments.
- **Logging:** Record program activities and errors.
- **Pytest:** Test the program functions.

## 4. Project Structure

```text
Project 1 (Log Analyzer)
│
├── Data
│   └── app.log
│
├── Src
│   ├── __init__.py
│   └── log_analyzer.py
│
├── Test
│   └── test_analyzer.py
│
├── analyzer.log
├── summary.csv
└── README.md
```

## 5. Features

1. Reads log data from a text file.
2. Extracts dates, error types, and email addresses.
3. Counts the frequency of each error.
4. Generates a CSV report.
5. Handles missing files and unexpected errors.
6. Maintains a log of program activities.
7. Includes automated testing using Pytest.

## 6. How to Run the Project

### Step 1: Install Pytest

```bash
pip install pytest
```

### Step 2: Run the Log Analyzer

```bash
python Src/log_analyzer.py Data/app.log
```

### Step 3: Run Unit Tests

```bash
python -m pytest Test/test_analyzer.py -v
```

## 7. Output Files

- **summary.csv:** Contains error types and their counts.
- **analyzer.log:** Stores program activities and error messages.

## 8. Learning Outcomes

Through this project, I learned:

- File Handling in Python.
- Regular Expressions.
- Lists and Dictionaries.
- Collections and Counter.
- CSV File Handling.
- Command-Line Argument Parsing.
- Exception Handling.
- Logging.
- Unit Testing using Pytest.

## 9. Conclusion

The Log and Text Analyzer project demonstrates how Python can be used to automate log file analysis. It combines important Python concepts such as file handling, regular expressions, error counting, logging, and testing into one practical project.

This project helped strengthen my Python programming fundamentals and provided practical experience in building command-line applications.