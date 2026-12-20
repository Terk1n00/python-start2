n = int(input())
a = [int(input()) for _ in range(n)]

avg = sum(a) / n
print("Дней теплее среднего:", sum([x > avg for x in a]))