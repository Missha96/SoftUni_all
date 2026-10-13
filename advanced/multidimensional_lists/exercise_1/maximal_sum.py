rows, cols = map(int, input().split())

matrix = [[int(x) for x in input().split()] for _ in range(rows)]


def maximal_sum(matrix):
    max_sum = - float("inf")
    best_row, best_col = 0, 0
    submatrix_sum = 0
    for row in range(rows - 2):
        for col in range(cols - 2):
            submatrix_sum = (matrix[row][col] + matrix[row][col + 1] + matrix[row][col + 2] +
                              matrix[row + 1][col] + matrix[row + 1][col + 1] + matrix[row + 1][col + 2] +
                              matrix[row + 2][col] + matrix[row + 2][col + 1] + matrix[row + 2][col + 2])
            if submatrix_sum > max_sum:
                max_sum = submatrix_sum
                best_row = row
                best_col = col

    return best_row, best_col, max_sum

best_row, best_col, max_sum = maximal_sum(matrix)

print(f'Sum = {max_sum}')
for r in range(best_row, best_row + 3):
    print(*(matrix[r][best_col : best_col + 3]))

