import json
from pathlib import Path

employee = [
    {
    "id" : 102,
    "Name" : "Rahul",
    "Role" : "Cloud Admin",
    "city" : "Chennai"
},
{
    "id": 103,
    "name": "Arun",
    "role": "Data Engineer",
    "city": "Chennai"
}
]

output_file = Path(__file__).parent / "employee_output.json"

with open(output_file, 'w') as file:
    json.dump(employee, file, indent=4)

print("JSON created successfully")