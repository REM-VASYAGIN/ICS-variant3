# Лабораторна №11, завдання 2 (варіант 3)
# Текстовий файл elements.json містить відносні атомні маси хімічних елементів
# у форматі JSON. Програма:
#   1) виводить відносну атомну масу елемента за його назвою;
#   2) виводить дані про всі елементи, назва яких починається
#      літерою, заданою користувачем.

import json

with open("elements.json", "r", encoding="utf-8") as f:
    elements = json.load(f)            # JSON -> словник Python

# 1) пошук за назвою
name = input("Введіть назву хімічного елемента: ").strip().capitalize()
if name in elements:
    print(f"Відносна атомна маса елемента {name}: {elements[name]}")
else:
    print("Такого елемента у файлі немає")

# 2) пошук за першою літерою
letter = input("\nВведіть літеру: ").strip().upper()
found = False
for el_name in elements:
    if el_name.startswith(letter):
        print(f"{el_name}: {elements[el_name]}")
        found = True

if not found:
    print("Елементів на цю літеру не знайдено")
