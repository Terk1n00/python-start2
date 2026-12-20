prices = [120, 80, 450, 45, 990, 300, 75]

total = 0
for i in range(len(prices)):
    price = prices[i]
    if price == 120 or price == 450 or price == 990 or price == 75:
        print(price)
        total += price

print("Сумма:", total)