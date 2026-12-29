numbers = [10, 50, 30, 80, 10, 20]

unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

unique.sort()

if len(unique) >= 2:
    print("Second smallest:", unique[1])
else:
    print("Second smallest value not found")