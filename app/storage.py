"""Load and save the team's records in data/records.csv."""
import csv

def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""
    records = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                row["kwh"] = float(row["kwh"])
            except ValueError:
                continue
            records.append(row)
    return records


def save_records(records, path):
    """Write records to a CSV file at path with header and return the count written."""
    fieldnames = ["building", "month", "kwh"]
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow(record)
    return len(records)
