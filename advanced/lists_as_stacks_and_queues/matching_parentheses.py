string = input()

parentheses = []

for idx in range(len(string)):
    if string[idx] == '(':
        parentheses.append(idx)
    elif string[idx] == ')':
        start_idx = parentheses.pop()
        end_idx = idx + 1
        print(string[start_idx: end_idx])
