import pandas as pd

employees = {
    "id" : [1,2,3],
    "name" : ["Rahul", "Riya", "Nivetha"],
    "department" : ["Data", "Analytics", "Cloud"]
}

df = pd.DataFrame(employees)

print(df)