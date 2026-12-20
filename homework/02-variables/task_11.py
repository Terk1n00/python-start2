oms = input()
age = int(input())

print("Полис ОМС есть (да/нет):", oms)
print("Возраст:", age)

if oms == "да" and age < 18:
    print("Запись к педиатру")