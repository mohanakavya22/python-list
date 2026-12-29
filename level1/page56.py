numbers = [10, 20, 10, 30, 20, 10]

for i in numbers:
    if i not in numbers[:numbers.index(i)]:
        print(i, "appears", numbers.count(i), "times")