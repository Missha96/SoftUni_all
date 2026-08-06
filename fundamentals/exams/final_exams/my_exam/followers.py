followers = {}
command = input()
username = ''


while command != 'Log out':
    current_command = command.split(": ")
    action = current_command[0]
    username = current_command[1]
    if action == 'New follower':
        if username not in followers:
            followers[username] = {
                "Likes": 0,
                "Comments": 0
            }
    elif action == 'Like':
        count = int(current_command[2])
        if username in followers:
            followers[username]["Likes"] += count
        else:
            followers[username] = {
                "Likes": count,
                "Comments": 0
            }
    elif action == 'Comment':
        if username in followers:
            followers[username]["Comments"] += 1
        else:
            followers[username] = {
                "Likes": 0,
                "Comments": 1
            }
    elif action == "Blocked":
        if username not in followers:
            print(f"{username} doesn't exist.")
        else:
            del followers[username]
    command = input()

print(f'{len(followers)} followers')
for follower, data in followers.items():
    print(f'{follower}: {data["Likes"] + data["Comments"]}')
