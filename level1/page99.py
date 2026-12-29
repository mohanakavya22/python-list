names = ["Ravi", "Arun"]
phones = ["9876543210", "9876543211"]

while True:
    print("\n1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View Contacts")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        phone = input("Enter phone: ")

        names.append(name)
        phones.append(phone)

        print("Contact added")

    elif choice == 2:
        name = input("Enter name to search: ")

        if name in names:
            index = names.index(name)
            print("Phone:", phones[index])
        else:
            print("Contact not found")

    elif choice == 3:
        name = input("Enter name: ")

        if name in names:
            index = names.index(name)
            phones[index] = input("Enter new phone: ")
            print("Contact updated")
        else:
            print("Contact not found")

    elif choice == 4:
        name = input("Enter name to delete: ")

        if name in names:
            index = names.index(name)
            names.pop(index)
            phones.pop(index)
            print("Contact deleted")
        else:
            print("Contact not found")

    elif choice == 5:
        for i in range(len(names)):
            print(names[i], ":", phones[i])

    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice")