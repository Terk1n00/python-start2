n = int(input())
items = [input() for _ in range(n)]
target = input()

for i in range(n):
    if items[i] == target:
        print("Позиция:", i + 1)
        break