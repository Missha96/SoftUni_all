rows, cols = [int(x) for x in input().split(", ")]
matrix = []
seconds = 16
c_row = c_col = 0
b_row = b_col = 0

for row in range(rows):
    matrix.append(list(input()))
    for col in range(cols):
        if matrix[row][col] == "C":
            c_row, c_col = row, col
        elif matrix[row][col] == "B":
            b_row, b_col = row, col

initial_row, initial_col = c_row, c_col

MOVES = {
    "left": (0, -1),
    "right": (0, 1),
    "up": (-1, 0),
    "down": (1, 0),
}

result = None
time_needed = 0

while seconds > 0:
    command = input()

    if command == "defuse":
        if (c_row, c_col) == (b_row, b_col):
            if seconds >= 4:
                matrix[c_row][c_col] = "D"
                seconds -= 4
                result = "defused"
            else:
                matrix[c_row][c_col] = "X"
                time_needed = 4 - seconds
                result = "exploded"
            break
        seconds -= 2
    else:
        dr, dc = MOVES[command]
        seconds -= 1
        nr, nc = c_row + dr, c_col + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            c_row, c_col = nr, nc
            if matrix[c_row][c_col] == "T":
                matrix[c_row][c_col] = "*"
                result = "killed"
                break

    if seconds <= 0:
        result = "exploded"
        break

if result == "defused":
    print("Counter-terrorist wins!")
    print(f"Bomb has been defused: {seconds} second/s remaining.")
elif result == "killed":
    print("Terrorists win!")
else:
    print("Terrorists win!")
    print("Bomb was not defused successfully!")
    print(f"Time needed: {time_needed} second/s.")

matrix[initial_row][initial_col] = "C"
for row in matrix:
    print("".join(row))