from collections import deque

chocolates = [int(x) for x in input().split(", ")]
cups = deque([int(x) for x in input().split(", ")])
milkshakes = 0

while milkshakes < 5 and chocolates and cups:
    curr_choc = chocolates[-1]
    curr_cup = cups[0]
    if curr_cup <= 0 or curr_choc <= 0:
        if curr_choc <= 0:
            chocolates.pop()
        if curr_cup <= 0:
            curr_cup = cups.popleft()
        continue

    if curr_cup == curr_choc:
        milkshakes += 1
        chocolates.pop()
        cups.popleft()
    else:
        cups.rotate(-1)
        chocolates[-1] -= 5

if milkshakes == 5:
    print("Great! You made all the chocolate milkshakes needed!")
else:
    print("Not enough milkshakes.")

if not chocolates:
    print('Chocolate: empty')
else:
    print(f'Chocolate: {", ".join(map(str, chocolates))}')
if not cups:
    print("Milk: empty")
else:
    print(f'Milk: {", ".join(map(str, cups))}')
