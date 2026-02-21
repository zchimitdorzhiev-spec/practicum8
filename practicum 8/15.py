while True:
    secret = input("Ведущий вводит число: ").strip()
    if len(secret) != 4 or not secret.isdigit():
        print("Ошибка: введите четырёхзначное число.")
        continue
    if len(set(secret)) != 4:
        print("Ошибка: цифры не должны повторяться.")
        continue
    break

    print("\n" * 25)

attempts = 10
for attempt in range(1, attempts + 1):
    while True:
        guess = input(f"Попытка {attempt}: ").strip()
        if len(guess) != 4 or not guess.isdigit():
            print("Ошибка: введите четырёхзначное число.")
            continue
        break

        bulls = 0
        cows = 0
        used = [False] * 4

        for i in range(4):
            if guess[i] == secret[i]:
                bulls += 1
                used[i] = True

        for i in range(4):
            if guess[i] != secret[i]:
                for j in range(4):
                    if not used[j] and guess[i] == secret[j]:
                        cows += 1
                        used[j] = True
                        break

        print(f"Быков: {bulls} Коров: {cows}")

        if bulls == 4:
            print("Победа!")

    print("Проигрыш!")