# Лабораторна №12, завдання 1 (варіант 3)
# Функція, яка створює N рядків по M символів і виводить їх на екран.
# Вхідні параметри: алфавіт повідомлення (список символів), числа N і M.
# Функція НЕ повертає значення — вона лише виводить рядки.

import random


def print_rows(alphabet, n, m):
    for i in range(n):
        row = ""
        for j in range(m):
            row = row + random.choice(alphabet)
        print(row)


alphabet = list(input("Введіть символи алфавіту без пробілів (напр. abc01#): "))
n = int(input("Кількість рядків N: "))
m = int(input("Кількість символів у рядку M: "))

print_rows(alphabet, n, m)
