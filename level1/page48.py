numbers = [10, -5, 0, 20, -8, 0, 15]

positive = []
negative = []
zero = []

for i in numbers:
    if i > 0:
        positive.append(i)
    elif i < 0:
        negative.append(i)
    else:
        zero.append(i)

print("Positive:", positive)
print("Negative:", negative)
print("Zero:", zero)