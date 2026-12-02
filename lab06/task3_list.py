# Лабораторна №6, завдання 3 (варіант 3)
# Записати всі значення функції f(x) = 2^x / |x^2 + 1| + log2(| |x| + 1 |)
# у список. Вивести список у стовпчик.
# Вивести найбільше і найменше значення функції на проміжку.

import math


def f(x):
    return 2 ** x / abs(x ** 2 + 1) + math.log2(abs(abs(x) + 1))


a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
h = float(input("Введіть крок h: "))

spisok = []
x = a
while x <= b + h / 2:
    spisok.append(round(f(x), 4))
    x = x + h

print("Значення функції у стовпчик:")
for value in spisok:
    print(value)

print("Найбільше значення:", max(spisok))
print("Найменше значення:", min(spisok))
