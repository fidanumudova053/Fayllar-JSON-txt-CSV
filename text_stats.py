import string
from collections import Counter
while True:
    filename = input("Faylın adını daxil edin: ")
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
        break
    except FileNotFoundError:
        print("Belə fayl yoxdur! Yenidən daxil edin.")
lines = text.splitlines()
line_count = len(lines)
words = text.split()
clean_words = [
    word.strip(string.punctuation).lower()
    for word in words
]
clean_words = [word for word in clean_words if word]
char_with_spaces = len(text)
char_without_spaces = len(text.replace(" ", "").replace("\n", "").replace("\t", ""))
if clean_words:
    longest_word = max(clean_words, key=len)
    word_counts = Counter(clean_words)
    most_common_word, count = word_counts.most_common(1)[0]
else:
    longest_word = "Söz yoxdur"
    most_common_word = "Söz yoxdur"
    count = 0
print("Sətir sayi:", line_count)
print("Söz sayi:", len(words))
print("Simvol sayi (boşluqlarla):", char_with_spaces)
print("Simvol sayi (boşluqsuz):", char_without_spaces)
print("Ən uzun söz:", longest_word)
print("Ən çox təkrarlanan söz:", most_common_word)
print("Təkrarlanma sayi:", count)