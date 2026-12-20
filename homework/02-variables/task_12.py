subscription = input()
duration = int(input())

print("Подписка есть (да/нет):", subscription)
print("Длительность поездки, мин:", duration)

if subscription == "да" and duration <= 60:
    print("Поездка входит в подписку")