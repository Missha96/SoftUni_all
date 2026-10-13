row, col = map(int, input().split())

matrix = [[x for x in input().split()] for _ in range(row)]

counter = 0

for r in range(row - 1):
    for c in range(col - 1):
        current = matrix[r][c]
        next = matrix[r][c + 1]
        below = matrix[r + 1][c]
        diagonal = matrix[r + 1][c + 1]
        if current == next == below == diagonal:
            counter += 1
print(counter)
