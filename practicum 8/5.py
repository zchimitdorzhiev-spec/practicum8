str1 = input()
str2 = input()
str3 = input()
megastring = str1 + str2 + str3
for i in megastring:
 if megastring.count(i) == 1:
  print(i, end='')