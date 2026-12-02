# Лабораторна №10, завдання 1 (варіант 3)
# Файл start.txt містить фрагмент книги українською мовою.
# Визначити частоту, з якою зустрічаються літери українського алфавіту,
# і записати результат у файл fin.txt у форматі «літера: частота».
#
# Частота = кількість цієї літери / загальна кількість українських літер у тексті.

ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"   # 33 літери

with open("start.txt", "r", encoding="utf-8") as f:
    text = f.read().lower()          # великі й малі літери рахуємо разом

# словник: літера -> кількість
counts = {}
for letter in ALPHABET:
    counts[letter] = 0

for ch in text:
    if ch in counts:
        counts[ch] += 1

total = sum(counts.values())         # загальна кількість українських літер
print("Усього українських літер у тексті:", total)

with open("fin.txt", "w", encoding="utf-8") as f:
    for letter in ALPHABET:
        freq = counts[letter] / total
        f.write(f"{letter}: {freq:.4f}\n")
        print(f"{letter}: {freq:.4f}  ({counts[letter]} раз)")

print("Результат записано у файл fin.txt")
