# Лабораторна №17, завдання 2 (варіант 3)
# Файл agro.json містить словник з площею сільськогосподарських угідь
# трьох агрофірм (ключі — назви фірм).
# Обчислити відхилення площ від середнього арифметичного. Використати клас Series.
# Потрібна бібліотека:  pip install pandas

import json
import pandas as pd

with open("agro.json", "r", encoding="utf-8") as f:
    data = json.load(f)

areas = pd.Series(data)              # індекси Series — назви фірм
print("Площі угідь, га:")
print(areas)

mean = areas.mean()
print(f"\nСереднє арифметичне: {mean:.2f} га")

deviation = areas - mean             # від кожного елемента віднімається середнє
print("\nВідхилення від середнього, га:")
print(deviation.round(2))
