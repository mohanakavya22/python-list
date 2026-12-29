numbers = [0, 10, 0, 20, 30, 0, 40]

result = []

for i in numbers:
    if i != 0:
        result.append(i)

for i in numbers:
    if i == 0:
        result.append(i)

print("Result:", result)