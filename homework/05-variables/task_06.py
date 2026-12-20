number = int(input())
digits = str(number)

count = 0
for i in range(len(digits)):
    if int(digits[i]) > 6:
        count += 1

print("Цифр больше 6:", count)