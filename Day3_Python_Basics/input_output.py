"""Day 3: read and validate a simple transaction amount."""

amount_text = input("Enter a sample transaction amount: ").strip()

try:
    amount = float(amount_text)
    if amount < 0:
        print("Invalid amount: the amount cannot be negative.")
    else:
        print(f"Sample transaction amount: Rs. {amount:.2f}")
except ValueError:
    print("Invalid input: enter a number such as 250 or 250.50.")
