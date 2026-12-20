length = int(input())
width = int(input())
height = int(input())
weight = float(input())

print("Длина, см:", length)
print("Ширина, см:", width)
print("Высота, см:", height)
print("Вес, кг:", weight)

if length + width + height <= 115 and weight <= 8:
    print("Можно взять в салон")