from collections import deque

quantities = [int(x) for x in input().split(", ")]  # substance
levels = deque([int(x) for x in input().split(", ")])  # crystal

potions = {
    110: "Brew of Immortality",
    100: "Essence of Resilience",
    90: "Draught of Wisdom",
    80: "Potion of Agility",
    70: "Elixir of Strength"
}

potions_made = []

while quantities and levels and len(potions_made) < 5:

    curr_qty = quantities.pop()
    curr_level = levels.popleft()
    curr_sum = curr_qty + curr_level

    if curr_sum in potions and potions[curr_sum] not in potions_made:
        potions_made.append(potions[curr_sum])
        continue
    possible_potions = [
        energy for energy in potions
        if energy < curr_sum and potions[energy] not in potions_made
    ]

    if possible_potions:
        best_energy = max(possible_potions)
        potions_made.append(potions[best_energy])
        reduced_level = curr_level - 20
    else:
        reduced_level = curr_level - 5


    if reduced_level > 0:
        levels.append(reduced_level)


if len(potions_made) == 5:
    print("Success! The alchemist has forged all potions!")
else:
    print("The alchemist failed to complete his quest.")
if potions_made:
    print(f'Crafted potions: {", ".join(potions_made)}')
if quantities:
    quantities.reverse()
    print(f'Substances: {", ".join(map(str, quantities))}')
if levels:
    print(f'Crystals: {", ".join(map(str, levels))}')
