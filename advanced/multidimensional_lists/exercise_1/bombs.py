matrix = [[int(x) for x in input().split()] for _ in range(int(input()))]

coordinates = input().split()

MOVES = [
    (-1, 0), (1, 0), (0, -1), (0, 1),
         (-1, -1), (-1, 1), (1, -1), (1, 1)
                                      ]

for crd in coordinates:
    row, col = map(int, crd.split(","))

    bomb_value = matrix[row][col]

    if bomb_value <= 0:
        continue

    for dr, dc in MOVES:
        r, c = row + dr, col + dc
        if 0 <= r < len(matrix) and 0 <= c < len(matrix[0]):
            if matrix[r][c] > 0:
                matrix[r][c] -= bomb_value

    matrix[row][col] = 0

alive_cells = 0
sum_cells = 0

for row in matrix:
    for cell in row:
        if cell > 0:
            alive_cells += 1
            sum_cells += cell

print(f'Alive cells: {alive_cells}')
print(f'Sum: {sum_cells}')

for row in matrix:
    print(*row)