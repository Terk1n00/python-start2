number = int(input())

digits = []
for digit in str(number):
    digits.append(int(digit))

first = digits[0]
result = [number] + [first * 10 + d for d in digits[1:]]

print(result)