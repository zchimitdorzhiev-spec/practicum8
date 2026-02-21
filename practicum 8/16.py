text = input()
stack = []
correct = True

for ch in text:
    if ch == '(':
        stack.append(ch)
    elif ch == ')':
        if not stack:
            correct = False
            break
        stack.pop()

if correct and not stack:
    print('good job!')
else:
    print('unluck')