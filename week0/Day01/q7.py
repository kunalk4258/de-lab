# Count the words in "the cat and the dog and the bird" into a dict.


text = "the cat and the dog and the bird"

word_count = {}

for word in text.split():

    word_count[word] = word_count.get(word,0) + 1

print(word_count)
