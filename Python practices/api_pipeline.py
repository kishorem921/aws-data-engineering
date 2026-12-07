import requests
import csv
import json
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logging.info("API request started")
response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
response.raise_for_status()

users = response.json()
logging.info(f"Retrieved {len(users)} users")

cleaned_users = []

for user in users:
    flat_record = {
            "name" : user["name"],
            "email" : user["email"],
            "city" : user["address"]["city"],
            "company_name" : user["company"]["name"]
        }
    cleaned_users.append(flat_record)

output_file = Path(__file__).parent/"cleaned_users_from_pipeline.json"

with open(output_file, "w") as file:
    json.dump(cleaned_users, file, indent=4)

logging.info("JSON file written")

output_file = Path(__file__).parent/ "CSV users from pipeline.csv"

with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)

    #header file
    writer.writerow([       
            "Name",
            "Email",
            "Company_name",
            "City"
        ])
    for i in cleaned_users:
            writer.writerow([
                i["name"].upper(),
                i["email"],
                i["company_name"].upper(),
                i["city"].upper()
            ])

logging.info("CSV file written")
