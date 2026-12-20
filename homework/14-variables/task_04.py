n = int(input())
temps = [int(input()) for _ in range(n)]

print("Жара была" if max(temps) > 30 else "Жары не было")