age = int(input("Возраст: "))
exp = input("Опыт работы есть (да/нет): ")

print("Подходит:", age >= 18 and age <= 65 and exp == "да")