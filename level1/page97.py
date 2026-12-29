names = ["Ravi", "Arun", "Kiran", "Mohan"]

marks = [
    [80, 90, 85],
    [70, 75, 80],
    [90, 95, 92],
    [60, 65, 70]
]

results = []

for i in range(len(names)):
    total = sum(marks[i])
    average = total / 3

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    results.append([names[i], total, average, grade])

results.sort(key=lambda x: x[1], reverse=True)

print("Exam Results:")

for i in range(len(results)):
    print("Rank:", i + 1)
    print("Name:", results[i][0])
    print("Total:", results[i][1])
    print("Average:", results[i][2])
    print("Grade:", results[i][3])
    print()