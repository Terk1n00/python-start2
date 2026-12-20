n = int(input())
a = [int(input()) for _ in range(n)]

print("Средний чек:", round(sum(a) / n, 2))