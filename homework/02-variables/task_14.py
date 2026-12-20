on_time = input()
score = int(input())

print("Сдана в срок (да/нет):", on_time)
print("Баллы:", score)

if on_time == "да" and score >= 10:
    print("Оценка: 5")