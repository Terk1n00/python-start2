line = input()

# Если в строке меньше трёх символов, берём всю строку
if len(line) >= 3:
    prizes = line[:3]
else:
    prizes = line

print("Призёры:", prizes)