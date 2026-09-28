n = int(input())

names = []
odd_set = set()
even_set = set()

for _ in range(n):
    names.append(input())

curr_row = 0
for name in names:
    sum_name = 0
    curr_row += 1
    for ch in name:
        sum_name += ord(ch)
    sum_name = sum_name // curr_row
    if sum_name % 2 == 0:
        even_set.add(sum_name)
    else:
        odd_set.add(sum_name)

odd_set_value = sum(odd_set)
even_set_value = sum(even_set)
if odd_set_value == even_set_value:
    print(*odd_set.union(even_set), sep=", ")
elif odd_set_value > even_set_value:
    print(*odd_set.difference(even_set), sep=", ")
elif even_set_value > odd_set_value:
    print(*even_set.symmetric_difference(odd_set), sep=", ")

