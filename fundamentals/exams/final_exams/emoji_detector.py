import re
text = input()
cool_threshold = 1

for char in text:
    if char.isdigit():
        cool_threshold *= int(char)

pattern = r'(\*\*|::)([A-Z][a-z]{2,})\1'

all_matches = re.finditer(pattern, text)

valid_emojis_count = 0
cool_emojis = []

for match in all_matches:
    full_emoji = match.group(0)
    emoji_word = match.group(2)

    valid_emojis_count += 1
    emoji_coolness = sum(ord(c) for c in emoji_word)

    if emoji_coolness >= cool_threshold:
        cool_emojis.append(full_emoji)

print(f"Cool threshold: {cool_threshold}")
print(f"{valid_emojis_count} emojis found in the text. The cool ones are:")

for cool_emoji in cool_emojis:
    print(cool_emoji)
