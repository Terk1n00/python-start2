n = int(input())
a = [input() for _ in range(n)]
b = [input() for _ in range(n)]
print("Заказы совпадают" if a == b else "Заказы различаются")