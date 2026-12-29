names = ["Ravi", "Arun", "Kiran", "Mohan"]
salaries = [25000, 30000, 20000, 40000]

total = sum(salaries)
average = total / len(salaries)

print("Total Salary:", total)
print("Average Salary:", average)
print("Highest Salary:", max(salaries))
print("Lowest Salary:", min(salaries))

print("Employees above average:")

for i in range(len(names)):
    if salaries[i] > average:
        print(names[i], salaries[i])