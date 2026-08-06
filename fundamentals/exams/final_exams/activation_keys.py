raw_activation_key = input()

command = input()
while command != 'Generate':
    current_command = command.split(">>>")
    action = current_command[0]
    if action == 'Contains':
        substring = current_command[1]
        if substring in raw_activation_key:
            print(f'{raw_activation_key} contains {substring}')
        else:
            print("Substring not found!")
    elif action == 'Flip':
        type_change = current_command[1]
        start_index = int(current_command[2])
        end_index = int(current_command[3])
        right_part = raw_activation_key[: start_index]
        left_part = raw_activation_key[end_index:]
        part_between = raw_activation_key[start_index:end_index]
        if type_change == 'Upper':
            raw_activation_key = right_part + part_between.upper() + left_part
            print(raw_activation_key)
        elif type_change == 'Lower':
            raw_activation_key = right_part + part_between.lower() + left_part
            print(raw_activation_key)
    elif action == 'Slice':
        start_index = int(current_command[1])
        end_index = int(current_command[2])
        right_part = raw_activation_key[:start_index]
        left_part = raw_activation_key[end_index:]
        raw_activation_key = right_part + left_part
        print(raw_activation_key)
    command = input()
print(f"Your activation key is: {raw_activation_key}")
