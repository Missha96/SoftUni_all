from collections import deque
number_of_commands = int(input())
numbers = deque()
for _ in range(number_of_commands):
    command = input().split()
    if command[0] == '1':
        numbers.appendleft(int(command[1]))
    elif command[0] == '2':
        if numbers:
            numbers.popleft()
    elif command[0] == '3':
        if numbers:
            max_number = max(numbers)
            print(max_number)
    elif command[0] == '4':
        if numbers:
            min_number = min(numbers)
            print(min_number)
print(*numbers, sep=", ")