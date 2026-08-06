import re

sentance = input()
searched_word = input()

pattern = fr'\b{searched_word}\b'

match = re.findall(pattern, sentance, re.IGNORECASE)

print(len(match))