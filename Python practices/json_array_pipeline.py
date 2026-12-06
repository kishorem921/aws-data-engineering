import json
from pathlib import Path

input_file = Path(__file__).parent / "emp.json"
output_file = Path(__file__).parent / "emp_cleaned.json"

with open(input_file, 'r') as file:
    employees = json.load(file)

for employee in employees:
    employee["name"] = employee["name"].upper()
    employee["department"] = employee["department"].upper()

with open(output_file, 'w') as file:
    json.dump(employees, file, indent=4)

print("JSON pipeline completed")