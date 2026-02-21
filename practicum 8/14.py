guessword = input()
hint = input()
print(hint)
print(guessword)
print('\n' * 25)

attempt = 10
current_state = ['*' for _ in range(len(guessword))]

while attempt > 0:
    attempt -= 1
    print(''.join(current_state))

    digital = int(input('Буква или слово (0 - буква, 1 - слово)?'))

    if digital == 1:
        if input('Введите слово: ') == guessword:
            print('Победа!')
            break
        else:
            print('Неверно! Осталось попыток:', attempt)

    elif digital == 0:
        letter = input('Введите букву: ')
        if letter in guessword:
            for i in range(len(guessword)):
                if guessword[i] == letter:
                    current_state[i] = letter

            if ''.join(current_state) == guessword:
                print(''.join(current_state))
                print('Победа!')
                break
        else:
            print('Нет такой буквы! Осталось попыток:', attempt)

if attempt == 0:
    print('Проигрыш! Загаданное слово:', guessword)