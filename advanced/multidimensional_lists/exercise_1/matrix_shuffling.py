rows, cols = map(int, input().split())

matrix = [[x for x in input().split()] for row in range(rows)]

line = input()

while line != "END":
    data = line.split()
    if len(data) != 5 or data[0] != "swap":
        print("Invalid input!")
    else:
        try:
            row1, col1, row2, col2 = map(int, data[1:5])

            if 0 <= row1 < rows and 0 <= col1 < cols and 0 <= row2 < rows and 0 <= col2 < cols:
                matrix[row1][col1], matrix[row2][col2] = matrix[row2][col2], matrix[row1][col1]

                for row in matrix:
                    print(*row)
            else:
                print("Invalid input!")
        except ValueError:
            print("Invalid input!")

    line = input()
