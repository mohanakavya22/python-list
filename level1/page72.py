list1 = [10, 20, 30]
list2 = [20, 40, 50]

result = []

for i in list1 + list2:
    if i not in result:
        result.append(i)

print("Union:", result)