from collections import deque


names = deque(input().split())
turns = int(input())

while len(names) > 1:
    names.rotate(1 - turns)
    print(f'Removed {names.popleft()}')
print(f'Last is {names.popleft()}')
