bottles = int(input("Количество бутылок: "))

boxes_ok = bottles % 6 == 0
pallets_ok = bottles % 4 == 0

can_send = boxes_ok and pallets_ok
print(can_send)