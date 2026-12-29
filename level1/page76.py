numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

maximum = numbers[0]
current = numbers[0]

for i in range(1, len(numbers)):
    current = max(numbers[i], current + numbers[i])

    if current > maximum:
        maximum = current

print("Maximum sublist sum:", maximum)