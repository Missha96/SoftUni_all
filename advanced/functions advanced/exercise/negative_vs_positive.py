numbers = list(map(int,input().split()))

def negatives(numbers):
    result = 0
    for num in numbers:
        if num < 0:
            result += num
    return result


def positives(numbers):
    result = 0
    for num in numbers:
        if num > 0:
            result += num
    return result
print(negatives(numbers))
print(positives(numbers))
if abs(negatives(numbers)) > positives(numbers):
    print("The negatives are stronger than the positives")
else:
    print("The positives are stronger than the negatives")