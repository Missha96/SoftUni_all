number_of_plants = int(input())
plants = {}

for plant in range(number_of_plants):
    plant_name, rarity = input().split("<->")
    plant_name = plant_name.strip()
    rarity = rarity.strip()
    plants[plant_name] = {
        "Rarity": rarity,
        "Rating": []
    }

command = input()
while command != 'Exhibition':
    command_parts = command.split(": ")
    action = command_parts[0].strip()
    if action == "Rate":
        plant_name, rating = command_parts[1].split(" - ")
        plant_name = plant_name.strip()
        rating = int(rating.strip())
        if plant_name not in plants.keys():
            print("error")
        else:
            plants[plant_name]["Rating"].append(rating)

    elif action == "Update":
        plant_name, rarity = command_parts[1].split(" - ")
        plant_name = plant_name.strip()
        rarity = rarity.strip()

        if plant_name not in plants:
            print("error")
        else:
            plants[plant_name]["Rarity"] = rarity

    elif action == "Reset":
        plant_name = command_parts[1].strip()
        if plant_name not in plants:
            print("error")
        else:
            plants[plant_name]["Rating"] = []

    command = input()
print("Plants for the exhibition:")
for plant, data in plants.items():
    all_ratings = data["Rating"]
    if all_ratings:
        average_rating = sum(all_ratings) / len(all_ratings)
    else:
        average_rating = 0
    print(f'- {plant}; Rarity: {data["Rarity"]}; Rating: {average_rating:.2f}')
