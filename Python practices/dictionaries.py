employee = { "id": 101, "name": "Kishore M", "Role" : "Data Engineer", "City" : "Rameswaram"}
print(employee)

for i in employee.values(): # to print values only
    print(i)

for key in employee.keys(): # to print keys only
    print(key)

for key, value in employee.items():  # to print both key and value
    print(key, value)

for key, value in employee.items():  
    print(f"{key} : {value}")