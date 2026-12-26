"""Exercise 5: calculate the sum from 1 to n using a while loop."""

try:
    n = int(input("Enter a positive integer: "))
    if n < 1:
        print("Please enter an integer greater than zero.")
    else:
        total = 0
        current = 1
        while current <= n:
            total += current
            current += 1
        print(f"Sum from 1 to {n} = {total}")
except ValueError:
    print("Invalid input. Please enter a whole number.")
