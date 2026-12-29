products = []
quantities = []
prices = []

while True:
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    products.append(name)
    quantities.append(quantity)
    prices.append(price)

    choice = input("Add another product? (yes/no): ")

    if choice == "no":
        break

subtotal = 0

for i in range(len(products)):
    total = quantities[i] * prices[i]
    subtotal += total
    print(products[i], ":", total)

discount = subtotal * 0.10
final_bill = subtotal - discount

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Final Bill:", final_bill)