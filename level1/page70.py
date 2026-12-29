numbers = [10, 20, 30, 20, 40, 10]

for i in numbers:
    if numbers.count(i) > 1:
        print("First repeating:", i)
        break