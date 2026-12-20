paid = input("Заказ оплачен (да/нет): ")
stock = input("Товар есть (да/нет): ")
address = input("Адрес указан (да/нет): ")

print("Можно отправлять:", paid == "да" and stock == "да" and address == "да")
print("Позвонить покупателю:", paid == "да" and address == "нет")