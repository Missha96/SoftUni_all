import re

string = input()

pattern = r'(\b_)([A-Za-z0-9]+)\b'
result = []
match = re.finditer(pattern, string)
for matches in match:
    result.append(matches.group(2))
print(",".join(result))
