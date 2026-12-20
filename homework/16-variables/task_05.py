n = int(input())
a = [input() for _ in range(n)]

print("Заполнено:", sum([1 for x in a if x]))