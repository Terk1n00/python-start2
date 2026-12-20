n = int(input())
a = [int(input()) for _ in range(n)]

res = next((x for x in a if x < 0), "нет")
print("Первое отрицательное:", res)