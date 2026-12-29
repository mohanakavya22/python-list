list1 = [10, 20, 20, 30, 40]
list2 = [20, 20, 40, 50]

result = []

temp = list2.copy()

for i in list1:
    if i in temp:
        result.append(i)
        temp.remove(i)

print("Intersection:", result)