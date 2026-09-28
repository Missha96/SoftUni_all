from collections import deque

robots_data = input().split(";")
robots = []

for robot in robots_data:
    name, time = robot.split("-")
    robots.append({"name": name,
                   "time": int(time),
                   "busy_until": 0})

hours, minutes, seconds = [int(x) for x in input().split(":")]
start_time_in_seconds = hours * 3600 + minutes * 60 + seconds

products = deque()
while True:
    product = input()
    if product == "End":
        break
    products.append(product)

while products:
    current_product = products.popleft()
    start_time_in_seconds += 1
    for robot in robots:
        if robot["busy_until"] <= start_time_in_seconds:
            robot["busy_until"] = start_time_in_seconds + robot["time"]
            h = start_time_in_seconds // 3600
            m = (start_time_in_seconds % 3600) // 60
            s = (start_time_in_seconds % 3600) % 60
            h %= 24
            print(f'{robot["name"]} - {current_product} [{h:02d}:{m:02d}:{s:02d}]')
            break
    else:
        products.append(current_product)


