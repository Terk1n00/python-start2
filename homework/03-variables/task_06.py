total = 0
count = 0

while True:
    grade = int(input())
    print("Оценка (0 — конец):", grade)
    
    if grade == 0:
        break
    
    total += grade
    count += 1

print("Средний балл:", round(total / count, 2))