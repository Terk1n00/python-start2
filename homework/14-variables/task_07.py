n = int(input())
a = [int(input()) for _ in range(n)]

print(a.count(0), len(a) - a.count(0))