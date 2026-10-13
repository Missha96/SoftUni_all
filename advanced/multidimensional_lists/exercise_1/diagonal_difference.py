n = int(input())

matrix = [[int(x) for x in input().split()] for _ in range(n)]

primary_diagonal = [matrix[i][i] for i in range(n)]
sum_diagonal = sum(primary_diagonal)

secondary_diagonal = [matrix[i][n - 1 - i] for i in range(n)]
sum_secondary = sum(secondary_diagonal)
difference = abs(sum_diagonal - sum_secondary)

print(difference)
