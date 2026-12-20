total = 0
count = 0

while True:
    number = int(input())
    print("Число (0 — конец):", number)
    
    if number == 0:
        break
    
    total += number
    count += 1

print("Сумма:", total)
print("Количество:", count)