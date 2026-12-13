import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent / "employees1.csv"

df = pd.read_csv(file_path)

df["salary"] = [50000, 60000, 55000, 65000, 52000, 70000]

data_employees = df[df["department"] == "data"]
print(data_employees)

data_employees.to_csv("data_department.csv" , index=False) 

selected_df = df[["name","salary"]]

selected_df.to_csv("employee_salary.csv", index=False)
