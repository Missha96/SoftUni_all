n = int(input())

longest = []
for _ in range(n):
    first_set, second_set = input().split("-")
    start_1, end_1 = [int(x) for x in first_set.split(",")]
    start_2, end_2 = [int(x) for x in second_set.split(",")]

    set_1 = set(range(start_1, end_1 + 1))
    set_2 = set(range(start_2, end_2 + 1))

    current_intersection = set_1.intersection(set_2)

    if len(current_intersection) > len(longest):
        longest = list(current_intersection)

print(f'Longest intersection is {longest} with length {len(longest)}')

