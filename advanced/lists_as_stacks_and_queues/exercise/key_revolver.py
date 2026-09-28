from collections import deque

bullet_price = int(input())
barrel_size = int(input())
bullets_size = [int(x) for x in input().split()]
locks_size = deque([int(x) for x in input().split()])
prize = int(input())

bullets = 0
bullets_in_barrel = 0

while len(bullets_size) > 0 and len(locks_size) > 0:
    if bullets_size:
        current_bullet = bullets_size.pop()
        current_lock = locks_size[0]
        bullets += 1
        bullets_in_barrel += 1
        if current_bullet <= current_lock:
            print("Bang!")
            locks_size.popleft()
        else:
            print("Ping!")
    if bullets_in_barrel == barrel_size:
        if bullets_size:
            print("Reloading!")
            bullets_in_barrel = 0

if not locks_size:
    money_earned = prize - (bullets * bullet_price)
    print(f"{len(bullets_size)} bullets left. Earned ${money_earned}")
else:
    print(f"Couldn't get through. Locks left: {len(locks_size)}")
