number_of_people = int(input())
people = []
for _ in range(number_of_people):
    people.append(input())

people = set(people)
for person in people:
    print(f'{person}')