import requests

response = requests.get("https://jsonplaceholder.typicode.com/users")

#print(response.status_code)
print(response.json())

data = response.json()
#print(data[0])
#print(data[0]["name"])

# for i in data:
  #  print(f"{i["name"]} - {i["email"]} - {i["company"]["name"]}")

