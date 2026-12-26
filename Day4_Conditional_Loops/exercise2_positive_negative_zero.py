"""Exercise 2: classify a number as positive, negative or zero."""

try:
    number = float(input("Enter a number: "))
    if number > 0:
        print("Positive")
    elif number < 0:
        print("Negative")
    else:
        print("Zero")
except ValueError:
    print("Invalid input. Please enter a number.")
