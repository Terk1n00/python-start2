cash1 = input("Касса 1 открыта (да/нет): ")
cash2 = input("Касса 2 открыта (да/нет): ")
cash3 = input("Касса 3 открыта (да/нет): ")

open1 = cash1 == "да"
open2 = cash2 == "да"
open3 = cash3 == "да"

print("Касса 1 открыта (да/нет):", cash1)
print("Касса 2 открыта (да/нет):", cash2)
print("Касса 3 открыта (да/нет):", cash3)

print(open1 or open2 or open3)