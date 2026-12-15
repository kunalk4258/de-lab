# count_vowels(s) as a function, using in

s = str(input("Enter a word : "))

def count_vowels(s):

    count = 0
    for i in s:

        if i in "aeiouAEIOU":
            count += 1

    print(f"Vowels : {count}")

count_vowels(s)