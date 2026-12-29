students = ["Ravi", "Arun", "Kiran"]

attendance = [
    ["P", "P", "A", "P", "P"],
    ["P", "A", "P", "P", "A"],
    ["P", "P", "P", "P", "P"]
]

total_days = 5

for i in range(len(students)):
    present = attendance[i].count("P")
    percentage = (present / total_days) * 100

    print("Student:", students[i])
    print("Present:", present)
    print("Attendance:", percentage, "%")