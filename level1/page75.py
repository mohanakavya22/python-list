numbers = [1, 2, 3, 2, 4, 5, 6, 1]

current = [numbers[0]]
longest = [numbers[0]]

for i in range(1, len(numbers)):
    if numbers[i] > numbers[i - 1]:
        current.append(numbers[i])
    else:
        current = [numbers[i]]

    if len(current) > len(longest):
        longest = current.copy()

print("Longest increasing run:", longest)