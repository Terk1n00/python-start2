day = int(input())
hour = int(input())

print("День недели (1–7):", day)
print("Час (0–23):", hour)

if 1 <= day <= 5 and 9 <= hour <= 18:
    print("Оператор на связи")