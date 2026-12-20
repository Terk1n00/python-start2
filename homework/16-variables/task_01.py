n = int(input())
names = [input() for _ in range(n)]

first = names and names[0]
print("Первым обслужат:", first)