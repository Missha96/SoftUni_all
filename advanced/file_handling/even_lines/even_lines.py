PUNCTUATION_SIGNS = {"-", ",", ".", "!", "?"}

with open("text.txt") as file:
    for row, line in enumerate(file):
        if row % 2 == 0:
            for ch in PUNCTUATION_SIGNS:
                line = line.replace(ch, "@")

            print(*reversed(line.split()))