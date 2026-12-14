import csv
from pathlib import Path

file_path = Path(__file__).parent / "employees.csv"

with open(file_path, "r") as file:

    next(file)  # Skip header

    for line in file:

        row = line.strip().split(",")

        print(row[1])
        print(f"{row[1].upper()} - {row[2]}")