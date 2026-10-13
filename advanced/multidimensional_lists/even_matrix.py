rows = int(input())

matrix = []

for _ in range(rows):
    data = [int(x) for x in input().split(", ")]
    matrix.append(data)

even_matrix = [[x for x in row if x % 2 == 0] for row in matrix]

print(even_matrix)