number_of_students = int(input())
students = {}
for i in range(number_of_students):
    student, grade = input().split()
    if student not in students:
        students[student] = []
    students[student].append(float(grade))


for name, grades in students.items():
    avg = sum(grades) / len(grades)
    print(f"{name} -> {' '.join([f'{num:.2f}' for num in grades])} (avg: {avg:.2f})")
