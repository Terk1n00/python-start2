height = int(input("Рост, см: "))
age = int(input("Возраст: "))
adult = input("Со взрослым (да/нет): ")

can_ride = height >= 120 and (age >= 10 or adult == "да")
print("Можно на аттракцион:", can_ride)