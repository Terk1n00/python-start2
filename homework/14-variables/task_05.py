n = int(input())
a = [input() for _ in range(n)]

print("Все оплачены" if a.count("да") == n else "Есть неоплаченные")