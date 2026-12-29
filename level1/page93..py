tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        task = input("Enter task: ")
        tasks.append([task, "Pending"])
        print("Task added")

    elif choice == 2:
        for i in range(len(tasks)):
            print(i + 1, tasks[i][0], "-", tasks[i][1])

    elif choice == 3:
        index = int(input("Enter task number: "))
        if 1 <= index <= len(tasks):
            tasks[index - 1][1] = "Completed"
            print("Task completed")
        else:
            print("Invalid task number")

    elif choice == 4:
        index = int(input("Enter task number: "))
        if 1 <= index <= len(tasks):
            tasks.pop(index - 1)
            print("Task deleted")
        else:
            print("Invalid task number")

    elif choice == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice")