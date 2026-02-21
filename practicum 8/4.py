word = input()
for letter in word:
 if word.count(letter) == 3:
  print(letter)
  break