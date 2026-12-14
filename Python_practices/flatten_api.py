import requests
response = requests.get("https://jsonplaceholder.typicode.com/users")

data = response.json()

for user in data:
    flat_record = {
        "name" : user["name"],
        "id" : user["id"],
        "user_name" : user["username"],
        "email" : user["email"],
        "city" : user["address"]["city"],
        "company_name" : user["company"]["name"]
    }

    print(flat_record)