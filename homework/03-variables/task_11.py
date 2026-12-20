threshold = int(input())

print("Порог цены, руб.:", threshold)

count = 0

while True:
    price = int(input())
    if price == 0:
        break
    if price > threshold:
        count += 1

print("Дороже порога:", count)