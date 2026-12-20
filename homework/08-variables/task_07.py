n = 5
total = 0

for i in range(n):
    total += int(input())

print("Итоговая оценка:", round(total / n, 2))