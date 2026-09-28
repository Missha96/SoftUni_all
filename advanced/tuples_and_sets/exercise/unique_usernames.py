number_of_names = int(input())
names = []
for _ in range(number_of_names):
    names.append(input())

print(*set(names), sep="\n")
