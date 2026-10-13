from string import punctuation

with open("text.txt") as file, open("output.txt", "w") as output:
    letters = 0
    signs = 0
    for row, line in enumerate(file, start=1):
        letters = 0
        signs = 0
        for char in line:
            if char.isalpha():
                letters += 1
            elif char in punctuation:
                signs += 1
        output.write(f"Line {row}: {line} ({letters}) ({signs})\n")