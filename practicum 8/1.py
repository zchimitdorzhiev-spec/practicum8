text = input()
count1 = 0
count2 = 0
for idx_letter in range(len(text)):
    if text[idx_letter] == " ":
        print(text[idx_letter])
        for following_letters in range(len(text) - idx_letter):
            if text[idx_letter + following_letters] == " ":
                count1 += 1
            else:
                break
            if count2 < count1:
                count2 = count1
print(count2)