# Лабораторна №10, завдання 2 (варіант 3)
# Вивести на екран список файлів поточного каталогу,
# а файли, які починаються літерою «r», скопіювати у папку d:\R_FILES.

import os
import shutil

if os.name == "nt":                 # Windows
    DEST = r"d:\R_FILES"
else:                               # Linux / macOS (диска D немає)
    DEST = "R_FILES"

files = []
for name in os.listdir("."):        # "." — поточний каталог
    if os.path.isfile(name):        # беремо лише файли, без папок
        files.append(name)

print("Файли поточного каталогу:")
for name in files:
    print("  ", name)

# створюємо папку, якщо її ще немає
if not os.path.exists(DEST):
    os.makedirs(DEST)

copied = 0
for name in files:
    if name.lower().startswith("r"):
        shutil.copy(name, DEST)
        print("Скопійовано:", name)
        copied += 1

print(f"Скопійовано файлів: {copied}, папка: {DEST}")
