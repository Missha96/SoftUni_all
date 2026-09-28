n = int(input())

elements = []

for el in range(n):
    elements.extend(input().split())

print(*set(elements), sep="\n")
