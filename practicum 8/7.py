sentense = input()
words = sentense.split(' ')
lenght = map(len, words)
print(min(lenght))