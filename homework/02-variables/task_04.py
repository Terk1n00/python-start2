start = int(input())
end = int(input())
arrived = int(input())

print("Начало интервала, ч:", start)
print("Конец интервала, ч:", end)
print("Курьер приехал, ч:", arrived)

if start <= arrived <= end:
    print("Вовремя")