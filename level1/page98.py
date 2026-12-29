categories = []
descriptions = []
amounts = []

while True:
    category = input("Enter category: ")
    description = input("Enter description: ")
    amount = float(input("Enter amount: "))

    categories.append(category)
    descriptions.append(description)
    amounts.append(amount)

    choice = input("Add another expense? (yes/no): ")

    if choice == "no":
        break

print("\nExpense Details:")

for i in range(len(amounts)):
    print(descriptions[i], "-", amounts[i])

print("Total Expenses:", sum(amounts))

unique = []

for category in categories:
    if category not in unique:
        unique.append(category)

print("\nCategory-wise Expenses:")

for category in unique:
    total = 0

    for i in range(len(categories)):
        if categories[i] == category:
            total += amounts[i]

    print(category, ":", total)