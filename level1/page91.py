names = []
marks = []

while True:
    name = input("Enter student name: ")
    mark = int(input("Enter student marks: "))

    names.append(name)
    marks.append(mark)

    choice = input("Add another student? (yes/no): ")

    if choice == "no":
        break

print("\nStudent Records:")

for i in range(len(names)):
    print(names[i], ":", marks[i])

average = sum(marks) / len(marks)

print("Class Average:", average)