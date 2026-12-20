n = int(input())
prev = None

max_run = 0
run = 0

for i in range(n):
    x = int(input())
    if x == prev:
        run += 1
    else:
        run = 1
    prev = x
    
    if run > max_run:
        max_run = run

print("Повторов подряд:", max_run)