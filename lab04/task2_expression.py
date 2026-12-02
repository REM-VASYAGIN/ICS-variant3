# Лабораторна №4, завдання 2 (варіант 3)
# Обчислити значення виразу
#   R = 12(x^2 + sin y) + sqrt(z^2 + 1) / log3(| |z| + 0.07 |)
# Обчислення винесено в окрему функцію.

import math


def calc_r(x, y, z):
    """Повертає значення виразу R."""
    numerator = math.sqrt(z ** 2 + 1)
    denominator = math.log(abs(abs(z) + 0.07), 3)   # логарифм за основою 3
    return 12 * (x ** 2 + math.sin(y)) + numerator / denominator


x = float(input("Введіть x: "))
y = float(input("Введіть y: "))
z = float(input("Введіть z: "))

# знаменник дорівнює 0, коли |z| + 0.07 = 1, тобто |z| = 0.93
if abs(abs(z) - 0.93) < 1e-12:
    print("Помилка: при |z| = 0.93 знаменник дорівнює нулю")
else:
    R = calc_r(x, y, z)
    print("R =", round(R, 4))
