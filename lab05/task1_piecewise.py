# Лабораторна №5, завдання 1 (варіант 3)
# Обчислити значення функції залежно від значення аргументу:
#
#          | log2(3x) - 7*sqrt(x),     x >= 5.1
#   f(x) = | e^x + 2x^3,               -0.7 < x < 5.1
#          | e^x + sin(x + pi/4),      x <= -0.7

import math

x = float(input("Введіть x: "))

if x >= 5.1:
    f = math.log2(3 * x) - 7 * math.sqrt(x)
elif x > -0.7:                       # сюди потрапляємо лише якщо x < 5.1
    f = math.exp(x) + 2 * x ** 3
else:                                # x <= -0.7
    f = math.exp(x) + math.sin(x + math.pi / 4)

print("f(x) =", round(f, 4))
