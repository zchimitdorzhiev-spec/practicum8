text = input()
words = text.split(' ')
words.sort(key=len)
print(words)