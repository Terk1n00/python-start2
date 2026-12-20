n = int(input())
days = ["Обычный день"] * n
for i in range(6, n, 7):
    days[i] = "Праздник"
print(days[-1])
