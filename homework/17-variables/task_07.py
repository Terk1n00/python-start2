n = int(input())
a = [input() for _ in range(n)]

print("Начать со срочного" if "срочно" in a else "Начать с обычного")