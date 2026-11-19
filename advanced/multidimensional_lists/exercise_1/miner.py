n = int(input())
commands = input().split()
matrix = []
m_row, m_col = 0, 0
coal_qty = 0
e_row, e_col = 0, 0

coal_set = set()

for row in range(n):
    matrix.append(input().split())
    for col in range(n):
        if matrix[row][col] == 's':
            m_row, m_col = row, col
        elif matrix[row][col] == 'c':
            coal_set.add((row, col))
MOVES = {
    "left": (0, -1),
    "right": (0, 1),
    "up": (-1, 0),
    "down": (1, 0)
}

game_over = False

for command in commands:
    dr, dc = MOVES[command]
    new_m_row, new_m_col = m_row + dr, m_col + dc

    if not (0 <= new_m_row < n and 0 <= new_m_col < n):
        continue

    if matrix[new_m_row][new_m_col] == 'c':
        coal_qty += 1
        matrix[new_m_row][new_m_col] = '*'
        coal_set.remove((new_m_row, new_m_col))
        m_row, m_col = new_m_row, new_m_col
        if len(coal_set) == 0:
            print(f"You collected all coal! ({new_m_row}, {new_m_col})")
            game_over = True
            break

    elif matrix[new_m_row][new_m_col] == 'e':
        print(f'Game over! ({new_m_row}, {new_m_col})')
        game_over = True
        break
    else:
        m_row, m_col = new_m_row, new_m_col

if not game_over:
    print(f"{len(coal_set)} pieces of coal left. ({m_row}, {m_col})")