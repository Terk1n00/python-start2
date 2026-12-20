n = int(input())
a = [int(input()) for _ in range(n)]

zeros = sum([x == 0 for x in a])
print("Просрочено: {:.2f}%".format(zeros / n * 100))