count = 0
while True:
    s = input().strip()
    s = s.replace(' ', '')
    digits = [int(ch) for ch in s]
    count += 1

    if len(digits) % 2 == 0:
        half = len(digits) // 2
        if sum(digits[:half]) == sum(digits[half:]):
            print(count)
            break         