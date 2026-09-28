first_set = set(map(int, input().split()))
second_set = set(map(int, input().split()))
n = int(input())

for _ in range(n):
    line = input().split()
    command = line[0] + " " + line[1]
    numbers = [int(x) for x in line[2:]]

    if command == 'Add First':
        first_set.update(numbers)
    elif command == 'Add Second':
        second_set.update(numbers)
    elif command == 'Remove First':
        first_set.difference_update(numbers)
    elif command == 'Remove Second':
        second_set.difference_update(numbers)
    elif command == 'Check Subset':
        if first_set.issubset(second_set) or second_set.issubset(first_set):
            print("True")
        else:
            print("False")

print(*sorted(first_set), sep=", ")
print(*sorted(second_set), sep=", ")

