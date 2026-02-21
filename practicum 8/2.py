text = input()
count = 0
max_count = 0
for i in range(len(text) - 1):
 if text[i] == text[i + 1]:
  count += 1
  if count > max_count:
   max_count = count
 else:
  count = 0
print(max_count + 1)