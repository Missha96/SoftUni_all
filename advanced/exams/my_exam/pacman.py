n = int(input())
units_of_health = 100
matrix = []
p_row, p_col = 0, 0
stars = 0
freeze = False

for _ in range(n):
    matrix.append(list(input()))
for row in range(n):
    for col in range(n):
        if matrix[row][col] == 'P':
            p_row, p_col = row, col
        elif matrix[row][col] == '*':
            stars += 1

MOVES = {
    "left": (0, -1),
    "right": (0, 1),
    "up": (-1, 0),
    "down": (1, 0)
}
while True:
    command = input()

    if command == 'end':
        matrix[p_row][p_col] = 'P'
        print("Pacman failed to collect all the stars.")
        break
    matrix[p_row][p_col] = '-'
    dr, dc = MOVES[command]
    p_row, p_col = p_row + dr, p_col + dc
    for command in MOVES:
        dr, dc = MOVES[command]
        new_p_row, new_p_col = p_row + dr, p_col + dc

    if p_row < 0:
        p_row = n - 1
    elif p_row >= n:
        p_row = 0
    if p_col < 0:
        p_col = n - 1
    elif p_col >= n:
        p_col = 0

    cur_cell = matrix[p_row][p_col]

    if matrix[p_row][p_col] == '*':
        stars -= 1
        matrix[p_row][p_col] = '-'
        if stars == 0:
            matrix[p_row][p_col] = 'P'
            print("Pacman wins! All the stars are collected.")
            break
    elif matrix[p_row][p_col] == 'F':
        freeze = True
        matrix[p_row][p_col] = '-'

    elif cur_cell == 'G':
        matrix[p_col][p_row] = '-'
        if freeze:
            freeze = False
        else:
            units_of_health -= 50
            if units_of_health == 0:
                matrix[p_row][p_col] = 'P'
                print(f'Game over! Pacman last coordinates [{p_row},{p_col}]')
                break
print(f'Health: {units_of_health}')
if stars > 0:
    print(f'Uncollected stars: {stars}')

for row in matrix:
    print("".join(row))
