total = 0

while True:
    steps = int(input())
    print("Шаги за день (0 — конец):", steps)
    
    if steps == 0:
        break
    
    total += steps

print("Всего шагов:", total)