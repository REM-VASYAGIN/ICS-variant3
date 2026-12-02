# Лабораторна №12, завдання 3 (варіант 3)
# Основна програма, яка підключає модуль pentagon.py
# (файл pentagon.py повинен лежати в тій самій папці).

import pentagon

a = float(input("Введіть сторону правильного п'ятикутника a: "))

if a <= 0:
    print("Сторона повинна бути додатною")
else:
    r = pentagon.inscribed_radius(a)
    R = pentagon.circumscribed_radius(a)
    print(f"Радіус вписаного кола r = {r:.4f}")
    print(f"Радіус описаного кола R = {R:.4f}")
