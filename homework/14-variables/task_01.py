n = int(input())
a = [input() for _ in range(n)]

for i in range(n):
    print(i + 1, ". ", a[i], sep="")