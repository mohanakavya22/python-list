items = [10, "Hello", 20, "Python", 30, 5.5, True]

result = [i for i in items if isinstance(i, (int, float)) and not isinstance(i, bool)]

print("Numeric values:", result)