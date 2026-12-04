try:
    number = int(input("Enter your age: "))
    print(f"Your age is:{number}")
except ValueError:
    print("Invalid age")