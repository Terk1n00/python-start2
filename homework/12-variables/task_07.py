n = int(input())
a = [int(input()) for _ in range(n)]
b = a.copy()
c = a

b.append(int(input()))

print("a == b:", a == b)
print("a is b:", a is b)
print("a is c:", a is c)
print("a:", a)
print("b:", b)
b.pop()
print("a == b:", a == b)