# Project 3: Python Farm Records Manager

**Author:** Muhammad Abduljeleel Shinaola  
**Language:** Python 3  
**Project type:** Independent demonstration

## Purpose

A small command-line application for recording farm income and expenses and calculating a basic net cash balance.

## Features

- Add income and expense records.
- Validate the date, category and amount.
- Use decimal arithmetic for monetary values.
- Save records in a CSV file.
- Calculate total income, total expenses and net cash balance.
- Store the CSV beside the Python script, regardless of the terminal's current directory.

## Run

Install Python 3, open a terminal in this folder and run:

```bash
python farm_manager.py
```

The application creates `farm_records.csv` in this project folder when the first record is saved. Keep a backup of this file because it contains the records entered.

## Possible improvements

- Add edit and delete functions.
- Filter records by date or production cycle.
- Separate farm enterprises.
- Export monthly reports.
- Add a graphical interface and more automated tests.

## Limitations

This is a learning prototype, not production accounting software. It does not provide double-entry bookkeeping, inventory valuation, tax calculations, user authentication or secure multi-user access.
