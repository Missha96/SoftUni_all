from collections import deque

rows, cols = [int(x) for x in input().split()]

text = deque(input())

matrix = []

for row in range(rows):