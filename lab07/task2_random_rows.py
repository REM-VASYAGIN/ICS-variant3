# Лабораторна №7, завдання 2 (варіант 3)
# Згенерувати N рядків довжиною N символів, заповнених випадковими
# літерами англійського алфавіту. Вивести всі рядки, а потім рядок,
# у якому найчастіше зустрічається літера «o».

import random
import string

n = int(input("Введіть N: "))

letters = string.ascii_lowercase       # 'abcdefghijklmnopqrstuvwxyz'

rows = []
for i in range(n):
    s = ""
    for j in range(n):
        s = s + random.choice(letters)
    rows.append(s)

print("Згенеровані рядки:")
for i in range(n):
    print(f"{i + 1:3}: {rows[i]}   (літер 'o': {rows[i].count('o')})")

# шукаємо рядок з найбільшою кількістю літер 'o'
best = rows[0]
for s in rows:
    if s.count("o") > best.count("o"):
        best = s

if best.count("o") == 0:
    print("Літера 'o' не зустрічається в жодному рядку")
else:
    print("Найчастіше літера 'o' зустрічається в рядку:", best,
          "-", best.count("o"), "раз(и)")
