import json
from pathlib import Path

input_file = Path(__file__).parent / "employee.json"

output_file = Path(__file__).parent / "employee_cleaned.json"

with open(input_file, 'r') as file: 
    data = json.load(file)  #Extract file

data["Name"] = data["Name"].upper()  # transform data in the file
data["Department"] = data["Department"].upper() # transform data in the file

with open(output_file, 'w') as file: 
    json.dump(data, file, indent=4) #load data into the destination file

print("JSON Pipeline Completed")