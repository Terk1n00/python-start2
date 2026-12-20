months = int(input())
days = int(input())

print("Отработано месяцев:", months)
print("Дней отпуска:", days)

if months >= 6 and days >= 14:
    print("Отпуск доступен")
else:
    print("Отпуск пока недоступен")