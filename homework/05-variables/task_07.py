n = int(input())

for i in range(n):
    temp = int(input())
    if i == 0 or temp < minimum:
        minimum = temp
        day = i + 1

print("Холоднее всего:", minimum, "(день", str(day) + ")")