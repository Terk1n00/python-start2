year = int(input("Год: "))

div4 = year % 4 == 0
div100 = year % 100 == 0
div400 = year % 400 == 0

is_leap = div4 and (not div100 or div400)
print(is_leap)