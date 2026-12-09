# Count the vowels in a string

s = input()

# arr = ['a','e','i','o','u','A','E','I','O','U']

count = 0

# for i in s:
#     for j in arr:

#         if(i == j):
#             count += 1

for i in s:
    ch = i
    if ch in "aeiouAEIOU":
        count += 1

print(count)
