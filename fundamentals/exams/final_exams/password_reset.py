password = input()
new_password = ''
line = input()
while line:
    command = line.split()
    if command[0] == "Done":
        break
    elif command[0] == 'TakeOdd':
        for index in range(len(password)):
            if index % 2 != 0:
                new_password += password[index]
        password = new_password
        print(password)
    elif command[0] == 'Cut':
        index = int(command[1])
        length = int(command[2])
        right_part = password[:index]
        left_part = password[index + length:]
        password = right_part + left_part
        print(password)

    elif command[0] == 'Substitute':
        substring = command[1]
        substitute = command[2]
        if substring in password:
            password = password.replace(substring, substitute)
            print(password)
        else:
            print("Nothing to replace!")
    line = input()
print(f'Your password is: {password}')