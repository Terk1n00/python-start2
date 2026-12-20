n = int(input())
print("Число показаний:", n)

total = 0
for i in range(n):
    x = int(input())
    print("Показание, °C:", x)
    total += x
    if i == 0 or x < minimum:
        minimum = x

print("Минимум:", minimum)
print("Среднее:", round(total / n, 2))