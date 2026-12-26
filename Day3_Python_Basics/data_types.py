"""Day 3: common Python data types."""

transaction_id = "TXN1001"   # str
amount = 1250.50              # float
number_of_transactions = 3   # int
is_successful = True         # bool

print("Transaction ID:", transaction_id, "| Type:", type(transaction_id).__name__)
print("Amount:", amount, "| Type:", type(amount).__name__)
print("Transaction count:", number_of_transactions, "| Type:", type(number_of_transactions).__name__)
print("Successful:", is_successful, "| Type:", type(is_successful).__name__)
