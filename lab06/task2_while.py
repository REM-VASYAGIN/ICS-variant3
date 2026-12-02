# Лабораторна №6, завдання 2 (варіант 3)
# Ті самі обчислення, але за допомогою циклу з передумовою (while).
# f(x) = 2^x / |x^2 + 1| + log2(| |x| + 1 |)

import math


def f(x):
    return 2 ** x / abs(x ** 2 + 1) + math.log2(abs(abs(x) + 1))


a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
h = float(input("Введіть крок h: "))

print("     x    |    f(x)")
print("----------+----------")
x = a
while x <= b + h / 2:      # h/2 — запас на похибку дробових чисел
    print(f"{x:9.3f} | {f(x):9.4f}")
    x = x + h
