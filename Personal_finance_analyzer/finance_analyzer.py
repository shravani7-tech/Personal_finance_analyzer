expenses = [
    ("Food", 250),
    ("Travel", 500),
    ("Food", 300),
    ("Shopping", 700),
    ("Travel", 200),
    ("Food", 150),
    ("Bills", 1000),
    ("Shopping", 400)
]

# Total Spending
total_expense = sum(amount for category, amount in expenses)
print(f"Total Spending: ₹{total_expense}")


# Category-wise Spending
totals = {}

for category, amount in expenses:
    if category in totals:
        totals[category] += amount
    else:
        totals[category] = amount

print("\nCategory-wise Spending:")
for category, amount in totals.items():
    print(f"{category}: ₹{amount}")


# Highest Spending
highest_spending = ""
spend = 0

for category, amount in totals.items():
    if amount > spend:
        spend = amount
        highest_spending = category


# Lowest Spending
lowest_spending = ""
lowest = float("inf")

for category, amount in totals.items():
    if amount < lowest:
        lowest = amount
        lowest_spending = category


# Average Spending
avg = total_expense / len(expenses)


# Number of Transactions
trans = len(expenses)


# Search Category
choice = input("\nEnter category: ")

if choice in totals:
    print(f"You spent ₹{totals[choice]} on {choice}.")
else:
    print("No expenses found for this category.")


# Final Analysis
print("\n--- Expense Analysis ---")
print(f"Highest Spending: {highest_spending}")
print(f"Amount: ₹{spend}")
print(f"Lowest Spending: {lowest_spending}")
print(f"Amount: ₹{lowest}")
print(f"Average Expense: ₹{avg:.2f}")
print(f"Transactions: {trans}")