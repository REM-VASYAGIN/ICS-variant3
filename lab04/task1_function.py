# Лабораторна №4, завдання 1 (варіант 3)
# Обчислити значення функції
#   f(x) = ((x - 4)^3 + ln x) / |x + ctg x|  +  cos^3(x + 2)

import math

x = float(input("Введіть x (x > 0): "))

if x <= 0:
    print("Помилка: ln x існує лише для x > 0")
else:
    # ctg x = 1 / tg x = cos x / sin x
    ctg = math.cos(x) / math.sin(x)
    f = ((x - 4) ** 3 + math.log(x)) / abs(x + ctg) + math.cos(x + 2) ** 3
    print("f(x) =", round(f, 4))
