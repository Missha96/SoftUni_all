number_of_commands = int(input())

parking = []

for _ in range(number_of_commands):
    command, number = input().split(", ")
    if command == "IN":
        if number not in parking:
            parking.append(number)
    elif command == 'OUT':
        if number in parking:
            parking.remove(number)
if parking:
    print("\n".join(parking))
else:
    print('Parking Lot is Empty')

