code = input()

parts = []
current = ""

for i in range(len(code)):
    if code[i] == "-":
        parts.append(current)
        current = ""
    else:
        current += code[i]
parts.append(current)

print("Год:", parts[1])
print("Номер:", parts[2])