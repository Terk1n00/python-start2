total = 0

for i in range(6):
    x = int(input())
    if i % 2 == 0:
        total += x

print("Сумма:", total)