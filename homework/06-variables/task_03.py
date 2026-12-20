values = [100, 250, 80, 300, 45]

total = 0
for i in range(len(values)):
    total += values[i]

print("Сумма:", total)
print("Среднее:", round(total / len(values), 2))