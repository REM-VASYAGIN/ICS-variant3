# Лабораторна №13, завдання 2 (варіант 3)
# Основна програма: підключає модуль triangle.py,
# створює 4 екземпляри класу TRIANGLE і демонструє роботу всіх методів.

from triangle import TRIANGLE

triangles = [
    TRIANGLE(3, 4, 5),      # прямокутний трикутник, площа 6
    TRIANGLE(5, 5, 5),      # рівносторонній
    TRIANGLE(7, 8, 10),
    TRIANGLE(1, 2, 10),     # такого трикутника не існує
]

for i, t in enumerate(triangles, start=1):
    print(f"--- Трикутник {i} ---")
    t.ShowDim()
    if t.IsSet():
        print("Трикутник існує")
    else:
        print("Трикутник з такими сторонами не існує")
    t.CalcSquare()
    t.ShowSquare()
