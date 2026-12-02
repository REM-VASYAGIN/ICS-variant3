# Лабораторна №6, завдання 1 (варіант 3)
# Протабулювати функцію f(x) = 2^x / |x^2 + 1| + log2(| |x| + 1 |)
# на проміжку [a; b] з кроком h за допомогою циклу з параметром (for).

import math


def f(x):
    return 2 ** x / abs(x ** 2 + 1) + math.log2(abs(abs(x) + 1))


a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
h = float(input("Введіть крок h: "))

# кількість кроків; +1, щоб включити і точку b
n = int(round((b - a) / h)) + 1

print("     x    |    f(x)")
print("----------+----------")
for i in range(n):
    x = a + i * h
    print(f"{x:9.3f} | {f(x):9.4f}")
