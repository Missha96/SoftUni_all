rows, cols = map(int, input().split(", "))

matrix = []

for _ in range(rows):
    data = [int(x) for x in input().split(", ")]
    matrix.append(data)

max_sum = -float("inf")
sub_matrix = []

for row in range(rows - 1):
    for col in range(cols - 1):
        current = matrix[row][col]
        next = matrix[row][col+1]
        below = matrix[row + 1][col]
        diagonal = matrix[row+1][col+1]

        sum_elements = current + next + below + diagonal
        if sum_elements > max_sum:
            max_sum = sum_elements
            sub_matrix = [[current, next], [below, diagonal]]

print(*sub_matrix[0])
print(*sub_matrix[1])
print(max_sum)

