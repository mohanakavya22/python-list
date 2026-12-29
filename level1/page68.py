numbers = [10, 20, 30, 40, 20, 50]

for i in range(len(numbers)):
    if numbers[i] in numbers[:i]:
        print("Duplicate number:", numbers[i])
        break