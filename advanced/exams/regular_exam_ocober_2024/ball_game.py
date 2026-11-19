from collections import deque

strength_of_kick = [int(x) for x in input().split()]
values_of_the_accuracy = deque([int(x) for x in input().split()])
goals = 0

while strength_of_kick and values_of_the_accuracy:
    curr_strength = strength_of_kick[-1]
    curr_accuracy = values_of_the_accuracy[0]
    curr_sum = curr_strength + curr_accuracy
    if curr_sum == 100:
        strength_of_kick.pop()
        values_of_the_accuracy.popleft()
        goals += 1
    elif curr_sum < 100:
        if curr_strength < curr_accuracy:
            strength_of_kick.pop()
        elif curr_strength > curr_accuracy:
            values_of_the_accuracy.popleft()
        elif curr_strength == curr_accuracy:
            strength_of_kick[-1] = curr_strength + curr_accuracy
            values_of_the_accuracy.popleft()
    elif curr_sum > 100:
        curr_strength -= 10
        strength_of_kick[-1] = curr_strength
        values_of_the_accuracy.rotate(-1)

if goals == 3:
    print("Paul scored a hat-trick!")
elif goals == 0:
    print('Paul failed to score a single goal.')
elif goals > 3:
    print('Paul performed remarkably well!')
elif 0 < goals < 3:
    print("Paul failed to make a hat-trick.")

if goals > 0:
    print(f"Goals scored: {goals}")

if strength_of_kick:
    print(f'Strength values left: {", ".join([str(x) for x in strength_of_kick])}')
if values_of_the_accuracy:
    print(f'Accuracy values left: {", ".join([str(x) for x in values_of_the_accuracy])}')

