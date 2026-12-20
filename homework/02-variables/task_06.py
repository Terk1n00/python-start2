category = input()
amount = int(input())

print("Категория:", category)
print("Сумма покупки, руб.:", amount)

if category == "азс":
    cashback = amount * 0.05
else:
    cashback = 0

print(f"Кешбэк: {cashback:.2f} руб.")