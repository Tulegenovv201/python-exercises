def find_saddle_points(matrix):
    if not matrix or not matrix[0]:
        return []

    n = len(matrix)
    # Находим минимум для каждой строки
    row_mins = [min(row) for row in matrix]
    # Находим максимум для каждого столбца
    col_maxs = [max(matrix[i][j] for i in range(n)) for j in range(n)]

    saddle_points = []
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == row_mins[i] and matrix[i][j] == col_maxs[j]:
                saddle_points.append((matrix[i][j], i, j))

    return saddle_points

# Пример из задания
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

points = find_saddle_points(matrix)

if points:
    for val, row, col in points:
        print(f"Седловая точка: значение = {val}, координаты = (строка {row}, столбец {col})")
else:
    print("Седловых точек не найдено.")