n = 6
total = 0

for i in range(n):
    x = int(input())
    if i % 2 == 0:
        total += x

print("Сумма:", total)