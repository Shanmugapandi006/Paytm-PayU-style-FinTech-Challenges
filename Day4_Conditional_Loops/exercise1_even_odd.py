"""Exercise 1: identify whether an integer is even or odd."""

try:
    number = int(input("Enter an integer: "))
    if number % 2 == 0:
        print(number, "is even")
    else:
        print(number, "is odd")
except ValueError:
    print("Invalid input. Please enter a whole number.")
