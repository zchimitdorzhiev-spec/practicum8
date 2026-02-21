text = input("Введите предложение: ")
words = text.split()

if not words:
    exit()

first_word = words[0]
result = []

punctuation = '.,!?;:()[]{}"\''

for word in words[1:]:
    clean_word = word.strip(punctuation)
    if not clean_word:
        continue
    if clean_word != first_word:
        if len(set(clean_word.lower())) == len(clean_word):
            result.append(word)

if result:
    print("Результат:", ' '.join(result))
else:
    print("Нет подходящих слов.")