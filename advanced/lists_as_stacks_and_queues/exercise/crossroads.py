from collections import deque
green_light = int(input())
free_window = int(input())
cars_passed = 0
hits = 0
command = input()
car_queue = deque()

while command != 'END':
    if command == "green":
        current_green = green_light
        current_free = free_window

        while car_queue and current_green > 0:
            current_car = car_queue.popleft()
            car_len = len(current_car)
            if current_green >= car_len:
                current_green -= car_len
                cars_passed += 1
            else:
                remaining_car_len = car_len - current_green
                if free_window >= remaining_car_len:
                    cars_passed += 1
                else:
                    hit_idx = current_green + free_window
                    hits += 1
                    print('A crash happened!')
                    print(f'{current_car} was hit at {current_car[hit_idx]}.')
                    break
                current_green = 0
        if hits > 0:
            break
    else:
        car_queue.append(command)
    command = input()

if hits == 0:
    print('Everyone is safe.')
    print(f'{cars_passed} total cars passed the crossroads.')
