n = int(input())
a = [input() for _ in range(n)]
x = int(input()) - 1
y = int(input())
print(a[:x] + a[y:])