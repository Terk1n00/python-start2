n1 = int(input())
list1 = []
for i in range(n1):
    list1.append(int(input()))

n2 = int(input())
list2 = []
for i in range(n2):
    list2.append(int(input()))

result = list1 + list2
print(result)
print("Всего:", len(result))