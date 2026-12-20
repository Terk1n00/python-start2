n = int(input())
names = [input() for _ in range(n)]
scores = [int(input()) for _ in range(n)]

for i in range(n):
    print(names[i] + ":", scores[i])