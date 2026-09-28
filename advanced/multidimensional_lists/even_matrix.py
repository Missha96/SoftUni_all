rows = int(input())

matrix = []

for _ in range(rows):
    data = [int(x) for x in input().split(", ")]
    matrix.append(data)
    for x in data:
        if x % 2 != 0:
            matrix

print(matrix)