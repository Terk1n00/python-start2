# Считываем три параметра
start = int(input())
stop = int(input())
step = int(input())

# Выводим их с подписями
print("start:", start)
print("stop:", stop)
print("step:", step)

# Строим список чисел от start до stop (не включая stop) с шагом step
result = list(range(start, stop, step))

# Выводим результат
print(result)