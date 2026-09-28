n, m = input().split()

first_set = []
second_set = []

for _ in range(int(n)):
    first_set.append(input())

for _ in range(int(m)):
    second_set.append(input())

first_set = set(first_set)
second_set = set(second_set)
print(*first_set.intersection(second_set), sep="\n")