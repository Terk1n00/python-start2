n = 7
values = []

for i in range(n):
    values.append(int(input()))

result = []
for i in range(0, n, 2):
    result.append(values[i])

print(result)