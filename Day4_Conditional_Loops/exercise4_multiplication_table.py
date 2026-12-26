"""Exercise 4: print a multiplication table using a for loop."""

try:
    number = int(input("Enter a number: "))
    for multiplier in range(1, 11):
        print(f"{number} x {multiplier} = {number * multiplier}")
except ValueError:
    print("Invalid input. Please enter a whole number.")
