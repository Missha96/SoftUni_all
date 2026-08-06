all_stops = input()

command = input().split(":")
while command[0] != 'Travel':
    if command[0] == 'Add Stop':
        index = int(command[1])
        destination = command[2]
        if index <= len(all_stops):
            all_stops = all_stops[:index] + destination + all_stops[index:]
            print(all_stops)
        else:
            print(all_stops)
    elif command[0] == 'Remove Stop':
        start_index = int(command[1])
        end_index = int(command[2])
        if 0 <= start_index <= len(all_stops) and end_index < len(all_stops):
            all_stops = all_stops[:start_index] + all_stops[end_index + 1:]
            print(all_stops)
        else:
            print(all_stops)
    elif command[0] == 'Switch':
        old_string = command[1]
        switch_string = command[2]
        if old_string in all_stops:
            all_stops = all_stops.replace(old_string, switch_string)
            print(all_stops)
        else:
            print(all_stops)
    command = input().split(":")

print(f'Ready for world tour! Planned stops: {all_stops}')
