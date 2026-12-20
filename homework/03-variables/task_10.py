count = int(input())
total = 0

print("Число покупок:", count)

for i in range(count):
    price = int(input())
    print("Цена покупки, руб.:", price)
    total += price

print("Итого:", total, "руб.")