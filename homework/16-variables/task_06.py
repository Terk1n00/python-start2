n = int(input())
a = [int(input()) for _ in range(n)]

print("Закончилось позиций:", sum([x == 0 for x in a]))