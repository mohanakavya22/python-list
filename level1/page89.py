matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

for col in range(len(matrix[0])):
    largest = matrix[0][col]

    for row in range(len(matrix)):
        if matrix[row][col] > largest:
            largest = matrix[row][col]

    print("Column", col + 1, "largest:", largest)