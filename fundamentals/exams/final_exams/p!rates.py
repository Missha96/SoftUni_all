first_command = input()
cities = {}
gold_stolen = 0
while first_command != "Sail":
    current_command = first_command.split("||")
    city = current_command[0]
    population = int(current_command[1])
    gold = int(current_command[2])
    if city in cities:
        cities[city]["Population"] += population
        cities[city]["Gold"] += gold
    else:
        cities[city] = {
            "Population": population,
            "Gold": gold
        }
    first_command = input()

second_command = input()
while second_command != 'End':
    current_command = second_command.split("=>")
    action = current_command[0]
    if action == 'Plunder':
        city = current_command[1]
        people = int(current_command[2])
        gold = int(current_command[3])
        cities[city]["Population"] -= people
        cities[city]["Gold"] -= gold
        # gold_stolen += gold
        print(f"{city} plundered! {gold} gold stolen, {people} citizens killed.")
        gold_stolen = 0
        if cities[city]["Population"] <= 0 or cities[city]["Gold"] <= 0:
            del cities[city]
            print(f"{city} has been wiped off the map!")
    elif action == 'Prosper':
        city = current_command[1]
        add_gold = int(current_command[2])
        if add_gold < 0:
            print("Gold added cannot be a negative number!")
        else:
            cities[city]["Gold"] += add_gold
            total_gold = cities[city]["Gold"]
            print(f"{add_gold} gold added to the city treasury. {city} now has {total_gold} gold.")
    second_command = input()
if len(cities) > 0:
    print(f"Ahoy, Captain! There are {len(cities)} wealthy settlements to go to:")
    for city, data in cities.items():
        print(f'{city} -> Population: {data["Population"]} citizens, Gold: {data["Gold"]} kg')
else:
    print("Ahoy, Captain! All targets have been plundered and destroyed!")



