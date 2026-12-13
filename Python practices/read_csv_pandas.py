import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent / "employees1.csv"

df = pd.read_csv(file_path)

data_employees = df[df["department"] == "data"]
print(data_employees)

data_employees.to_csv("data_department.csv" , index=False) 


print(df)

print(df.head(2))   # to find top rows for sample

print(df.tail(3))   # to find last rows 

print(df.shape)    # to get dataset size

print(df.columns)  # to view column's names

print(df.dtypes)   # to view datatypes 

print(df.info())  # quick health check of dataset

print(df[["id","name"]])  # to view one or two columns' data

analytics_employees = df[df["department"] == "analytics"]  # filtering using pandas without using if and for loop

print(analytics_employees)

print(len(df))   #to count Total Records

print(df["department"].value_counts()) #Count by specific fields

print(df["department"].nunique())  # to count unique values in one field

print(df["department"].unique())  #show unique values in one field

print(df.groupby("department").size())

df["salary"] = [50000, 60000, 55000, 65000, 52000, 70000]

print(df)

print(int(df["salary"].mean()))  # to find mean

print(df["salary"].sum())   # to find sum value for salary column 

print(df["salary"].median())  #to find median

print(df["salary"].max())  # to find max value

