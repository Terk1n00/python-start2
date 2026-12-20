n = int(input())
scores = [int(input()) for _ in range(n)]

best = sorted(scores, reverse=True)[:3]
print("Лучшие:", best)
print("Исходный:", scores)