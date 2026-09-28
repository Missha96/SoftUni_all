from collections import deque
qty_of_water = int(input())
people = deque()
while True:
    line = input()
    if line == 'End':
        break
    elif line != 'Start':
        if line.isdigit():
            if int(line) <= qty_of_water:
                print(f"{people.popleft()} got water")
                qty_of_water -= int(line)
            elif int(line) > qty_of_water:
                print(f"{people.popleft()} must wait")
        elif not line.isdigit():
            if line.startswith("refill"):
                litters = int(line.split()[1])
                qty_of_water += litters
            else:
                people.append(line)

print(f"{qty_of_water} liters left")

