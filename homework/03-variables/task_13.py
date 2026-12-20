n = int(input())

print("Число n:", n)

factorial = 1
for i in range(1, n + 1):
    factorial *= i

print(n, "!=", factorial)