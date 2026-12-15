"""
Simple Farm Records Manager
Author: Muhammad Abduljeleel Shinaola
Purpose: Independent learning and demonstration project.
"""
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

FILE = Path(__file__).with_name("farm_records.csv")
FIELDS = ["date", "activity", "category", "amount_naira", "notes"]


def load_records():
    """Read saved records, returning an empty list when no file exists."""
    if not FILE.exists():
        return []
    with FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != FIELDS:
            raise ValueError(
                "The records file has an unexpected format. "
                "Keep a backup and check its column headings."
            )
        return list(reader)


def save_record(record):
    """Append one validated record to the CSV file."""
    file_exists = FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(record)


def validate_record(record):
    """Validate a record and return its amount as a two-decimal string."""
    if record["category"] not in {"income", "expense"}:
        raise ValueError("Category must be income or expense.")

    if not record["activity"]:
        raise ValueError("Activity cannot be empty.")

    try:
        parsed_date = date.fromisoformat(record["date"])
    except ValueError as exc:
        raise ValueError("Enter a valid date in YYYY-MM-DD format.") from exc

    try:
        amount = Decimal(record["amount_naira"])
    except InvalidOperation as exc:
        raise ValueError("Enter a valid amount in naira.") from exc

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be a finite number greater than zero.")

    record["date"] = parsed_date.isoformat()
    record["amount_naira"] = f"{amount:.2f}"
    return record


def add_record():
    record = {
        "date": input("Date (YYYY-MM-DD): ").strip(),
        "activity": input("Activity (e.g. feed purchase, egg sales): ").strip(),
        "category": input("Category (income/expense): ").strip().lower(),
        "amount_naira": input("Amount in naira: ").strip(),
        "notes": input("Notes: ").strip(),
    }

    try:
        validate_record(record)
        save_record(record)
    except ValueError as error:
        print(f"Record not saved: {error}")
        return

    print("Record saved.")


def show_summary():
    records = load_records()
    income = sum(
        (Decimal(row["amount_naira"]) for row in records if row["category"] == "income"),
        Decimal("0.00"),
    )
    expenses = sum(
        (Decimal(row["amount_naira"]) for row in records if row["category"] == "expense"),
        Decimal("0.00"),
    )

    print(f"Total income:       ₦{income:,.2f}")
    print(f"Total expenses:     ₦{expenses:,.2f}")
    print(f"Net cash balance:   ₦{income - expenses:,.2f}")


def main():
    while True:
        print("\nFARM RECORDS MANAGER")
        print("1. Add record")
        print("2. View financial summary")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_record()
        elif choice == "2":
            try:
                show_summary()
            except (ValueError, KeyError) as error:
                print(f"Could not read the records: {error}")
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
