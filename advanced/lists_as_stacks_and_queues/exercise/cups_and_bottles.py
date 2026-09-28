from collections import deque

cups = deque(map(int, input().split()))
bottles = list(map(int, input().split()))
wasted_water = 0

while cups and bottles:
    curr_cup = cups[0]
    curr_bottle = bottles.pop()
    if curr_bottle >= curr_cup:
        wasted_water += (curr_bottle - curr_cup)
        cups.popleft()
    else:
        cups[0] -= curr_bottle


if bottles:
    print(f"Bottles: {' '.join(str(x) for x in bottles)}")
else:
    print(f'Cups: {" ".join(str(x) for x in cups)}')

print(f'Wasted litters of water: {wasted_water}')
