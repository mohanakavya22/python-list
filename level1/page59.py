list1 = [10, 20, 30, 40, 50]
list2 = [20, 40]

result = []

for i in list1:
    if i not in list2:
        result.append(i)

print("Difference:", result)