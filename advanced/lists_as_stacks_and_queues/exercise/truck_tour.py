from collections import deque

petrol_pumps = int(input())
pumps = deque()
pump_start = 0
stops = 0

for _ in range(petrol_pumps):
    curr_petrol, curr_distance = input().split()
    pumps.append({'fuel': int(curr_petrol), "distance": int(curr_distance)})

while stops < petrol_pumps:
    fuel = 0
    for i in range(petrol_pumps):
        fuel += pumps[i]['fuel']
        distance = pumps[i]['distance']

        if fuel < distance:
            pumps.rotate(-1)
            pump_start += 1
            stops = 0
            break
        fuel -= distance
        stops += 1

print(pump_start)
