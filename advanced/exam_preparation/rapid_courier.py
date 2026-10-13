from collections import deque

packages = list(map(int, input().split()))
couriers = deque(map(int, input().split()))

total_delivered_weight = 0

while packages and couriers:
    curr_package = packages.pop()
    curr_courier = couriers.popleft()
    if curr_courier >= curr_package:
        total_delivered_weight += curr_package
        curr_courier -= 2 * curr_package
        if curr_courier > 0:
            couriers.append(curr_courier)
    else:
        curr_package -= curr_courier
        packages.append(curr_package)
        total_delivered_weight += curr_courier


print(f'Total weight: {total_delivered_weight} kg')
if not couriers:
    if not packages:
        print("Congratulations, all packages were delivered successfully by the couriers today.")
if packages and not couriers:
    print(f"Unfortunately, there are no more available couriers to deliver the following packages: {', '.join(map(str,packages))}")
if couriers and not packages:
    print(f"Couriers are still on duty: {', '.join(map(str, couriers))} but there are no more packages to deliver.")
