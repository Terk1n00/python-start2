balance = int(input())
n = int(input())
ops = [int(input()) for _ in range(n)]

print("Баланс:", balance + sum(ops))