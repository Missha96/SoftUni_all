n = int(input())

units_of_energy = 15
min_unit_of_nectar = 30
nectar = 0
restored = False

matrix = []
bee_r, bee_c = 0, 0

for row in range(n):
    line = list(input())
    if "B" in line:
        bee_r, bee_c = row, line.index("B")
        line[bee_c] = "-"
    matrix.append(line)



MOVES = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}

while True:
    units_of_energy -= 1
    dr, dc = MOVES[input()]
    bee_r = (bee_r + dr) % n
    bee_c = (bee_c + dc) % n

    cell = matrix[bee_r][bee_c]

    if cell.isdigit():
        nectar += int(cell)
        matrix[bee_r][bee_c] = "-"
    elif cell == "H":
        if nectar >= min_unit_of_nectar:
            print(f'Great job, Beesy! The hive is full. Energy left: {units_of_energy}')
        else:
            print('Beesy did not manage to collect enough nectar.')
        break
    if units_of_energy <= 0:
        if not restored and nectar >= min_unit_of_nectar:
            units_of_energy += nectar - min_unit_of_nectar
            restored = True
            nectar = min_unit_of_nectar
        else:
            print('This is the end! Beesy ran out of energy.')
            break

matrix[bee_r][bee_c] = "B"
for row in matrix:
    print("".join(row))
