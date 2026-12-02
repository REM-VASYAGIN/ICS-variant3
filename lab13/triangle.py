# Модуль triangle (лабораторна №13, завдання 2, варіант 3)
# Клас TRIANGLE (трикутник).
# Властивості: a, b, c — довжини сторін, S — площа.

import math


class TRIANGLE:
    def __init__(self, a, b, c):
        """Конструктор класу."""
        self.a = a
        self.b = b
        self.c = c
        self.S = 0

    def IsSet(self):
        """Перевіряє, чи існує трикутник з такими сторонами:
        кожна сторона повинна бути меншою за суму двох інших."""
        return (self.a > 0 and self.b > 0 and self.c > 0 and
                self.a + self.b > self.c and
                self.a + self.c > self.b and
                self.b + self.c > self.a)

    def CalcSquare(self):
        """Обчислює площу за формулою Герона."""
        if self.IsSet():
            p = (self.a + self.b + self.c) / 2          # півпериметр
            self.S = math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))
        else:
            self.S = 0
        return self.S

    def ShowSquare(self):
        """Виводить на екран площу трикутника."""
        if self.IsSet():
            print(f"Площа трикутника S = {self.S:.3f}")
        else:
            print("Трикутник не існує, площу обчислити неможливо")

    def ShowDim(self):
        """Виводить на екран розміри трикутника."""
        print(f"Сторони трикутника: a = {self.a}, b = {self.b}, c = {self.c}")
