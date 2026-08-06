string = input()

command = input()
all_commands = ['Translate', 'Includes', 'Start', 'Lowercase', 'FindIndex', 'Remove']
while command != "End":
    current_command = command.split()
    action = current_command[0]
    if action == 'Translate':
        char = current_command[1]
        replacement = current_command[2]
        string = string.replace(char, replacement)
        print(string)
    elif action == 'Includes':
        substring = current_command[1]
        if substring in string:
            print('True')
        else:
            print('False')
    elif action == 'Start':
        substring = current_command[1]
        if string.startswith(substring):
            print('True')
        else:
            print('False')
    elif action == 'Lowercase':
        string = string.lower()
        print(string)
    elif action == 'FindIndex':
        char = current_command[1]
        index = string.rfind(char)
        print(index)
    elif action == 'Remove':
        start_index = int(current_command[1])
        count = int(current_command[2])
        right_part = string[: start_index]
        left_part = string[count:]
        string = right_part + left_part
        print(string)
    command = input()
