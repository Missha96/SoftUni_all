number_of_heroes = int(input())
heroes = {}
for _ in range(number_of_heroes):
    hero_name, hit_points, mana_points = input().split()
    heroes[hero_name] = {
        "Hit points": int(hit_points),
        "Mana points": int(mana_points)
    }
command = input()
while command != 'End':
    current_command = command.split(" - ")
    action = current_command[0]
    if action == 'CastSpell':
        hero_name = current_command[1]
        mana_needed = int(current_command[2])
        spell_name = current_command[3]
        if mana_needed <= heroes[hero_name]["Mana points"]:
            heroes[hero_name]["Mana points"] -= mana_needed
            print(f'{hero_name} has successfully cast {spell_name} and now has {heroes[hero_name]["Mana points"]} MP!')
        else:
            print(f"{hero_name} does not have enough MP to cast {spell_name}!")
    elif action == 'TakeDamage':
        hero_name = current_command[1]
        damage = int(current_command[2])
        attacker = current_command[3]
        heroes[hero_name]["Hit points"] -= damage
        if heroes[hero_name]["Hit points"] > 0:
            print(f'{hero_name} was hit for {damage} HP by {attacker} and now has '
                  f'{heroes[hero_name]["Hit points"]} HP left!')
        else:
            del heroes[hero_name]
            print(f"{hero_name} has been killed by {attacker}!")
    elif action == 'Recharge':
        hero_name = current_command[1]
        amount = int(current_command[2])
        if heroes[hero_name]["Mana points"] + amount >= 200:
            amount_recovered = 200 - heroes[hero_name]["Mana points"]
            heroes[hero_name]["Mana points"] = 200
            print(f"{hero_name} recharged for {amount_recovered} MP!")
        else:
            heroes[hero_name]["Mana points"] += amount
            amount_recovered = amount
            print(f"{hero_name} recharged for {amount_recovered} MP!")
    elif action == 'Heal':
        hero_name = current_command[1]
        heel_amount = int(current_command[2])
        if heroes[hero_name]["Hit points"] + heel_amount >= 100:
            amount_recovered = 100 - heroes[hero_name]["Hit points"]
            heroes[hero_name]["Hit points"] = 100
            print(f"{hero_name} healed for {amount_recovered} HP!")
        else:
            heroes[hero_name]["Hit points"] += heel_amount
            amount_recovered = heel_amount
            print(f"{hero_name} healed for {amount_recovered} HP!")
    command = input()

for hero, data in heroes.items():
    print(f'{hero}\n  HP: {data["Hit points"]}\n  MP: {data["Mana points"]}')