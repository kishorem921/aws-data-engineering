try:
    number = int(input("Enter your age: "))
    print(f"Your age is:{number}")
except ValueError:
    print("Invalid age")

finally:
    print("Execution Completed")


try:
    result = 10 / 0

except Exception as e:
    print("Error:", e)

try:
    file = open("missing_file.txt")

except Exception as e:
    print("Error:", e)

finally:
    print("Task finished")