"""Exercise 3: find the largest of three numbers."""

try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))

    largest = a
    if b > largest:
        largest = b
    if c > largest:
        largest = c

    print("Largest number:", largest)
except ValueError:
    print("Invalid input. Please enter valid numbers.")
