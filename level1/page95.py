products = ["Laptop", "Mouse", "Keyboard"]
stock = [10, 20, 15]

while True:
    print("\n1. View Stock")
    print("2. Purchase Stock")
    print("3. Sell Product")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        for i in range(len(products)):
            print(products[i], ":", stock[i])

    elif choice == 2:
        name = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))

        if name in products:
            index = products.index(name)
            stock[index] += quantity
            print("Stock updated")
        else:
            print("Product not found")

    elif choice == 3:
        name = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))

        if name in products:
            index = products.index(name)

            if quantity > 0 and quantity <= stock[index]:
                stock[index] -= quantity
                print("Sale completed")
            else:
                print("Insufficient stock or invalid quantity")
        else:
            print("Product not found")

    elif choice == 4:
        break

    else:
        print("Invalid choice")