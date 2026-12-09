# Reverse a string two ways: slicing, then a loop.

s = input()

s1 = s[::-1]
print(s1)

s2 = ''

for i in s:
    s2 = i + s2

print(s2)