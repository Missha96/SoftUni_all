delivery = list(map(int, input().split()))
rack_capacity = int(input())

racks = 1
curr_capacity = rack_capacity
while delivery:
    first = delivery.pop()

    if first <= curr_capacity:
        curr_capacity -= first
    else:
        racks += 1
        curr_capacity = rack_capacity - first

print(racks)