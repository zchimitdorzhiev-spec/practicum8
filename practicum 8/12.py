import keyword
s = input().strip()
print(s.isidentifier() and not keyword.iskeyword(s))