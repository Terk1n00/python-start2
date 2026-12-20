n = int(input())

print("Число n:", n)

total = 0
for i in range(1, n + 1):
    total += i * i

print("Сумма квадратов:", total)