import re

text = input()

pattern = r'\b[A-Z][a-z]+ [A-Z][a-z]+\b'

result = re.findall(pattern, text)

for name in result:

    print(name, end=' ')