from collections import deque

color_str = deque(input().split())

main_colors = {"red", "yellow", "blue"}
secondary_colors = {"orange": {"red", "yellow"},
                    "purple": {"red", "blue"},
                    "green": {"yellow", "blue"},
                    }
colors_found = []

while color_str:
    first = color_str.popleft()
    last = color_str.pop() if color_str else ""
    for color in (first + last, last + first):
        if color in main_colors or color in secondary_colors:
            colors_found.append(color)
            break
    else:
        if len(first) > 1:
            color_str.insert(len(color_str) // 2, first[:-1])
        if len(last) > 1:
            color_str.insert(len(color_str) // 2, last[:-1])

valid_colors = []
for color in colors_found:
    if color in main_colors:
        valid_colors.append(color)
    elif color in secondary_colors:
        for c in secondary_colors[color]:
            if c not in colors_found:
                break
        else:
            valid_colors.append(color)
print(valid_colors)
