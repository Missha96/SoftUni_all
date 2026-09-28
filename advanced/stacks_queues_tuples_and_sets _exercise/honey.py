from collections import deque

bees = deque([int(x) for x in input().split()])
nectar = [int(x) for x in input().split()]
symbols = deque(input().split())

honey = 0

operators = {
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "*": lambda x, y: x * y,
    "/": lambda x, y: x / y if y != 0 else 0
}


while bees and nectar:
    curr_nectar = nectar.pop()

    if curr_nectar >= bees[0]:
        curr_bee = bees.popleft()
        curr_symbol = symbols.popleft()
        honey += abs(operators[curr_symbol](curr_bee, curr_nectar))

print(f"Total honey made: {honey}")
if bees:
    print(f"Bees left: {', '.join(map(str, bees))}")
if nectar:
    print(f"Nectar left: {', '.join(map(str, nectar))}")