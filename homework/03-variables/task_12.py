phrase = input()

print("Фраза:", phrase)

count = 0
for ch in phrase:
    if ch == " ":
        count += 1

print("Слов:", count + 1)