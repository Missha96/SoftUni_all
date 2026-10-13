n = int(input())

matrix = []
is_found = False

for i in range(n):
    row = list(input())
    matrix.append(row)

symbol = input()

for r in range(n):
    for c in range(len(matrix[r])):
        if matrix[r][c] == symbol:
            print(f'({r}, {c})')
            is_found = True
            break
    if is_found:
        break
if not is_found:
    print(f'{symbol} does not occur in the matrix')
