
import csv
import re
import argparse
import logging
from collections import Counter


# STEP 1: Read the log file
def read_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    return lines


# STEP 2: Extract dates, error types and emails
def pat(matches):

    date_pattern = r"\d{4}-\d{2}-\d{2}"
    error_pattern = r"ERROR\s+(\w+)"
    email_pattern = r"[\w.-]+@[\w.-]+\.\w+"

    dates = re.findall(date_pattern, matches)
    errors = re.findall(error_pattern, matches)
    emails = re.findall(email_pattern, matches)

    return dates, errors, emails


# STEP 3: Count errors
def count_errors(errors):
    counts = Counter(errors)
    return counts


# STEP 4: Save error counts to CSV
def save_counts(counts, filename):

    with open(filename, "w", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        writer.writerow(["Error Type", "Count"])

        for error_type, count in counts.items():
            writer.writerow([error_type, count]) 

# STEP 5: Main program
def main():

    parser = argparse.ArgumentParser(description="Log Analyzer")
    parser.add_argument("file_name")
    args = parser.parse_args()

    logging.basicConfig(
    filename="analyzer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

    try:
        data = read_file(args.file_name)

        all_dates = []
        all_errors = []
        all_emails = []

        for line in data:
            dates, errors, emails = pat(line)

            all_dates.extend(dates)
            all_errors.extend(errors)
            all_emails.extend(emails)

        counts = count_errors(all_errors)

        print("Dates:", all_dates)
        print("Errors:", all_errors)
        print("Emails:", all_emails)
        print("Error Counts:", counts)

        save_counts(counts, "summary.csv")

        logging.info("Analysis completed successfully")
        logging.info("Analysis completed successfully")
        print("Summary saved to summary.csv")

    except FileNotFoundError:
        logging.error("File not found")
        print("Error: File not found!")

    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print("Error:", e)

# STEP 6: Run the program
if __name__ == "__main__":
    main()
