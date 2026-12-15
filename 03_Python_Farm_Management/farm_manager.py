"""
Simple Farm Records Manager
Author: Muhammad Abduljeleel Shinaola
Purpose: Independent learning and demonstration project.
"""
import csv
from pathlib import Path

FILE = Path("farm_records.csv")
FIELDS = ["date", "activity", "category", "amount_naira", "notes"]


def load_records():
    if not FILE.exists():
        return []
    with FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_record(record):
    file_exists = FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(record)


def add_record():
    record = {
        "date": input("Date (YYYY-MM-DD): ").strip(),
        "activity": input("Activity (e.g. feed purchase, egg sales): ").strip(),
        "category": input("Category (income/expense): ").strip().lower(),
        "amount_naira": input("Amount in naira: ").strip(),
        "notes": input("Notes: ").strip(),
    }

    if record["category"] not in {"income", "expense"}:
        print("Category must be income or expense.")
        return

    if not record["date"] or not record["activity"]:
        print("Date and activity cannot be empty.")
        return

    try:
        amount = float(record["amount_naira"])
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Enter a valid amount greater than zero.")
        return

    record["amount_naira"] = f"{amount:.2f}"
    save_record(record)
    print("Record saved.")


def show_summary():
    records = load_records()
    income = sum(
        float(row["amount_naira"])
        for row in records
        if row["category"] == "income"
    )
    expenses = sum(
        float(row["amount_naira"])
        for row in records
        if row["category"] == "expense"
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
            show_summary()
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
