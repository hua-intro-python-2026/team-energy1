"""Load and save the team's records in data/records.csv."""
import csv

def save_records(records, path):
    """Write records to a CSV file at path with header and return the count written."""
    fieldnames = ["building", "month", "kwh"]
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow(record)
    return len(records)