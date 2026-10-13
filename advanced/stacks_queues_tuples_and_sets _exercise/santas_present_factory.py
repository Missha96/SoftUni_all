from _collections import deque

materials = [int(x) for x in input().split()]
magic_level = deque([int(x) for x in input().split()])

presents_magic_needed = {
    150: "Doll",
    250: "Wooden train",
    300: "Teddy bear",
    400: "Bicycle"
}
made_presents = {}

while materials and magic_level:
    curr_magic_level = materials[-1] * magic_level[0]
    if curr_magic_level in presents_magic_needed:
        present_made = presents_magic_needed[curr_magic_level]
        made_presents[present_made] = made_presents.get(present_made, 0) + 1
        materials.pop()
        magic_level.popleft()
    elif curr_magic_level < 0:
        materials.append(materials.pop() + magic_level.popleft())
    elif curr_magic_level > 0:
        magic_level.popleft()
        materials[-1] += 15
    else:
        if materials[-1] == 0:
            materials.pop()
        if magic_level[0] == 0:
            magic_level.popleft()

if ("Doll" in made_presents and "Wooden train" in made_presents) or ("Teddy bear" in made_presents and "Bicycle" in made_presents):
    print('The presents are crafted! Merry Christmas!')
else:
    print("No presents this Christmas!")

if materials:
    print(f'Materials left: {", ".join(map(str, reversed(materials)))}')

if magic_level:
    print(f'Magic left: {", ".join(map(str, magic_level))}')

for present, value in sorted(made_presents.items()):
    print(f"{present}: {value}")

