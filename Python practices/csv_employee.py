from pathlib import Path

input_file = Path(__file__).parent / "employees.csv"

output_file = Path(__file__).parent / "employees_cleaned.csv"

with open(input_file, "r") as infile:
    lines = infile.readlines()  #read all rows

with open(output_file, "w") as outfile:
    outfile.write(lines[0])

    for line in lines[1:]:
        row = line.strip().split(",")
        if not row[1].strip():
            continue
        row[1] = row[1].upper()  # convert names columns to uppercase
        outfile.write(",".join(row) + "\n") #write cleaned data to new CSV

print("CSV pipeline completed")