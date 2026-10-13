rows, cols = map(int, input().split(", "))

matrix = []
for _ in range(rows):
    matrix.append(map(int, input().split()))


sum_col = [sum(col) for col in zip(*matrix)]
print("\n".join(map(str, sum_col)))