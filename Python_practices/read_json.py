import json
from pathlib import Path

file_path = Path(__file__).parent/ "employee.json"

with open(file_path, 'r') as file:
    data = json.load(file)
    print(data)
    print(data["city"])