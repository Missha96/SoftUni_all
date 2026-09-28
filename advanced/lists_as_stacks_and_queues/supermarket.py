from collections import deque

people_queue = deque()

while True:
    line = input()
    if line == 'End':
        break
    elif line == "Paid":
        for _ in range(len(people_queue)):
            print(people_queue.popleft())
    else:
        people_queue.append(line)

print(f'{len(people_queue)} people remaining.')