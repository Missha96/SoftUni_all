import re

line = input()

pattern = r'(\d+)'
while line:
    matches = re.finditer(pattern, line)

    for match in matches:
        print(match.group(1), end=" ")

    line = input()
