n = int(input())

matrix = []

for i in range(n):
    matrix.append(list(map(int, input().split())))

sum_diagonal = 0

for i in range(n):
    sum_diagonal += matrix[i][i]

print(sum_diagonal)
