steps = [int(input()) for _ in range(7)]

total = 0
for i in range(len(steps)):
    total += steps[i]

print("Всего шагов:", total)