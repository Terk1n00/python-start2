secret = 37
attempts = 0

while True:
    guess = int(input())
    attempts += 1
    print("Ваша догадка:", guess)
    
    if guess == secret:
        print("Угадано с попытки", attempts)
        break
    elif guess > secret:
        print("Меньше")
    else:
        print("Больше")