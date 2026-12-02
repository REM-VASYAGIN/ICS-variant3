# Лабораторна №12, завдання 2 (варіант 3)
# Телефонний номер = код країни + код оператора + власне номер.
# Записати в список N номерів України (+38), оператора Kyivstar (098),
# номер складається з 7 випадкових цифр.
# Функція ПОВЕРТАЄ значення — створений номер.

import random


def make_phone():
    digits = ""
    for i in range(7):
        digits = digits + str(random.randint(0, 9))
    return "+38 (098) " + digits


n = int(input("Скільки номерів згенерувати? N = "))

phones = []
for i in range(n):
    phones.append(make_phone())

print("Список номерів:")
for p in phones:
    print(p)
