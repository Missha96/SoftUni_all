n = int(input())

def print_stars(size, stars):
    print(" " * (size - stars) + "* " * stars)
def upper_part(size):
    for row in range(1, size):
        print_stars(size, row)

def lower_part(size):
    for row in range(size, 0, -1):
        print_stars(size, row)

def print_rhombus(size):
    upper_part(size)
    lower_part(size)


print_rhombus(n)