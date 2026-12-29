numbers = [10, -5, 20, -8, 30, -2, 40]

negative = []
positive = []

for i in numbers:
    if i < 0:
        negative.append(i)
    else:
        positive.append(i)

result = negative + positive

print("Result:", result)