import requests
import json
from pathlib import Path

response = requests.get("https://jsonplaceholder.typicode.com/users")

users = response.json()

cleaned_users = []

for user in users:
    flat_record = {
            "name" : user["name"],
            "id" : user["id"],
            "user_name" : user["username"],
            "email" : user["email"],
            "city" : user["address"]["city"],
            "company_name" : user["company"]["name"]
        }
        
    cleaned_users.append(flat_record)

output_file = Path(__file__).parent/"cleaned_users.json"

with open(output_file, "w") as file:
    json.dump(cleaned_users, file, indent=4)

print("JSON file crteated from API successfully")
