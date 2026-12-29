numbers = [1, [2, 3], [4, [5, 6]], 7]

result = []

def flatten(items):
    for i in items:
        if isinstance(i, list):
            flatten(i)
        else:
            result.append(i)

flatten(numbers)

print("Flattened list:", result)