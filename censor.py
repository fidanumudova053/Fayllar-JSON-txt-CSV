import re
with open("bad_words.txt", "r", encoding="utf-8") as file:
    bad_words = file.read().splitlines()
with open("message.txt", "r", encoding="utf-8") as file:
    message = file.read()
total = 0
for word in bad_words:
    if word:
        message, count = re.subn(rf"\b{re.escape(word)}\b","*" * len(word),message,flags=re.IGNORECASE)
        total += count
with open("message_clean.txt", "w", encoding="utf-8") as file:
    file.write(message)
print("Təmizlənmiş mətn message_clean.txt faylina yazildi.")
print("Əvəz olunan sözlərin sayi:", total)