text = "Python java python C++ Java python list dict Python java"
words = text.lower().split()
word_count = dict()
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
most_common = max(word_count, key=word_count.get)
count = word_count[most_common]
print(f"Самое частое слово: {most_common}")
print(f"Количество повторений: {count}")