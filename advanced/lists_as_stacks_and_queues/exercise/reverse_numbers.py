from collections import deque

numbers = deque(input().split())
reversed_numbers = reversed(numbers)

print(*reversed_numbers)
