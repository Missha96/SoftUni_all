import re

count_of_inputs = int(input())

pattern = r'^!([A-Z][a-z]{2,})!:\[([A-Za-z]{8,})\]$'
translate = 0
final = ''
for text in range(count_of_inputs):
    current_text = input()
    match = re.match(pattern, current_text)
    if not match:
        print('The message is invalid')
    else:
        translate = " ".join(str(ord(char)) for char in match.group(2))
        print(f'{match.group(1)}: {translate}')
