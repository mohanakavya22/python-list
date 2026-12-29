numbers = [10, 50, 30, 80, 80, 20]

unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

unique.sort()

if len(unique) >= 2:
    print("Second largest:", unique[-2])
else:
    print("Second largest value not found")