n = int(input())

matrix = [[int(x) for x in input().split(", ")] for _ in range(n)]

sum_diagonal = 0
primary_diagonal = []
secondary_diagonal = []


for i in range(n):
    sum_diagonal += matrix[i][i]
    primary_diagonal.append(matrix[i][i])

secondary_diagonal = [matrix[i][n - 1 - i] for i in range(n)]

print(f'Primary diagonal: {", ".join(map(str, primary_diagonal))}. Sum: {sum(primary_diagonal)}')
print(f'Secondary diagonal: {", ".join(map(str, secondary_diagonal))}. Sum: {sum(secondary_diagonal)}')
