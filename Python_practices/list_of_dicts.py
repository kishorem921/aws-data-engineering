employees = [
    {
        "id": 101,
        "name": "Kishore",
        "department": "Data"
    },

    {
        "id": 102,
        "name": "Rahul",
        "department": "Analytics"
    },

    {
        "id": 103,
        "name": "Arun",
        "department": "Cloud"
    },
    {
        "id": 104, 
        "name": "Priya", 
        "department": "Data"
    },
    {
    "id": 105,
    "name": "Suresh",
    "department": "Cloud"
    },
    {
    "id": 106,
    "name": "Anita",
    "department": "Data"
    }
]

#for employee in employees:
 #   print(f"{employee["name"].upper()} - {employee["department"]}")

for employee in employees:
    if employee["department"] == "Cloud":
        print(f"{employee["id"]} - {employee["name"].upper()}")

#print(employees[0]["name"])
#print(employees[1]["department"])
#print(employees[2]["department"].upper())
#print(employees[2]["name"])

print(len(employees))

count = 0

for employee in employees:
    if employee["department"] == "Data":
        count += 1

print(count)

department_count = {}

for employee in employees:
    department = employee["department"]

    if department not in department_count:
        department_count[department] = 0

    department_count[department] += 1

print(department_count)