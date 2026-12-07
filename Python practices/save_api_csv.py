import requests
import csv
from pathlib import Path

response = requests.get("https://jsonplaceholder.typicode.com/users")

users = response.json()

output_file = Path(__file__).parent/ "API TO CSV users.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([       #header file
        "Name",
        "Email",
        "Company_name",
        "City"
    ])
    for i in users:
        writer.writerow([
            i["name"].upper(),
            i["email"],
            i["company"]["name"],
            i["address"]["city"].upper()
        ])

print("CSV file from API created successfully")