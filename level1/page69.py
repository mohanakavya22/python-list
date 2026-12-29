numbers = [10, 20, 30, 20, 10, 40]

for i in numbers:
    if numbers.count(i) == 1:
        print("First non-repeating:", i)
        break