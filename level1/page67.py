numbers = [1, 2, 3, 5, 6]

n = 6

expected = n * (n + 1) // 2

actual = 0

for i in numbers:
    actual += i

missing = expected - actual

print("Missing number:", missing)