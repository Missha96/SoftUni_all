string = input()

parenthesis = {
    "(": ")",
    "[": "]",
    "{": "}"
}
curr_parenthesis = []

for ch in string:
    if ch in parenthesis:
        curr_parenthesis.append(ch)
    elif ch in parenthesis.values():
        if not curr_parenthesis:
            print("NO")
            break
        last = curr_parenthesis.pop()
        if parenthesis[last] != ch:
            print("NO")
            break
else:
    if curr_parenthesis:
        print("NO")
    else:
        print("YES")