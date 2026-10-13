n = int(input())

matrix = []

for _ in range(n):
    data = [int(x) for x in input().split(", ")]
    matrix.append(data)

even_matrix = [element for row in matrix for element in row]

print(even_matrix)
