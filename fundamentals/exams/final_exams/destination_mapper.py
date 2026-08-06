import re

string = input()
pattern = r'(=[A-Z][A-Za-z]{2,}=)|(\/[A-Z][A-Za-z]{2,}\/)'

match = re.finditer(pattern, string)
destinations = [destination.group()[1:-1] for destination in match]
count = sum(len(destination) for destination in destinations)

print(f"Destinations: {', '.join(destinations)}")
print(f"Travel Points: {count}")
