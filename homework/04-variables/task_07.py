days = int(input())
start = int(input())
step = int(input())

total = 0
for i in range(days):
    total += start + i * step

print("Всего:", total, "км")