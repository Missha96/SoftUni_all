from collections import deque

qty_of_food = int(input())

queue = deque(map(int, input().split()))

print(max(queue))

while queue:
    order = queue[0]
    if order <= qty_of_food:
        qty_of_food -= order
        queue.popleft()
    else:
        break

if not queue:
    print('Orders complete')
else:
    remaining_orders = " ".join(map(str, (queue)))
    print(f'Orders left: {remaining_orders}')
