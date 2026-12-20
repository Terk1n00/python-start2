age = int(input("Возраст: "))
print("Льготный билет:", age < 18 or age >= 65)
print("Полный билет:", age >= 18 and age < 65)