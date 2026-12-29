titles = ["Python", "Java", "HTML"]
authors = ["Guido", "James", "Tim"]
status = ["Available", "Available", "Issued"]

while True:
    print("\n1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. View Books")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        title = input("Enter book title: ")
        author = input("Enter author: ")

        titles.append(title)
        authors.append(author)
        status.append("Available")

        print("Book added")

    elif choice == 2:
        title = input("Enter book title: ")

        if title in titles:
            index = titles.index(title)
            print("Author:", authors[index])
            print("Status:", status[index])
        else:
            print("Book not found")

    elif choice == 3:
        title = input("Enter book title: ")

        if title in titles:
            index = titles.index(title)

            if status[index] == "Available":
                status[index] = "Issued"
                print("Book issued successfully")
            else:
                print("Book already issued")
        else:
            print("Book not found")

    elif choice == 4:
        title = input("Enter book title: ")

        if title in titles:
            index = titles.index(title)

            if status[index] == "Issued":
                status[index] = "Available"
                print("Book returned successfully")
            else:
                print("Book is already available")
        else:
            print("Book not found")

    elif choice == 5:
        for i in range(len(titles)):
            print(titles[i], "-", authors[i], "-", status[i])

    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice")