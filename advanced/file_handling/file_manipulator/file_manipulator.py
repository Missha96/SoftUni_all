import os


while True:
    line = input()
    if line == 'End':
        break
    command, file_name, *args = line.split("-")
    if command == "Create":
        open(file_name, "w").close()

    elif command == 'Add':
        with open(file_name, "a") as file:
            file.write(args[0] + "\n")
    elif command == 'Replace':
        try:
            with open(file_name, "r+") as file:
                content = file.read()
                old_string = args[0]
                new_string = args[1]
                file.seek(0)
                file.truncate(0)
                file.write(content.replace(old_string, new_string))
        except FileNotFoundError:
            print("An error occurred")

    elif command == "Delete":
        try:
            os.remove(file_name)
        except FileNotFoundError:
            print("An error occurred")