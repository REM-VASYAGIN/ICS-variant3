# Лабораторна №14, завдання 1 (варіант 3)
# Записати у файл headers.txt текстовий зміст усіх заголовків (H1-H6)
# веб-сторінки.
# Потрібні бібліотеки:  pip install requests beautifulsoup4

import requests
from bs4 import BeautifulSoup

DEFAULT_URL = "https://uk.wikipedia.org/wiki/Python"

url = input(f"Введіть адресу сторінки (Enter — {DEFAULT_URL}): ").strip()
if url == "":
    url = DEFAULT_URL

# деякі сайти не відповідають програмам без "підпису" браузера
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers, timeout=15)
response.encoding = response.apparent_encoding     # щоб кирилиця не "ламалась"

soup = BeautifulSoup(response.text, "html.parser")

# find_all зі списком тегів знаходить заголовки в тому порядку, як вони йдуть на сторінці
found = soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])

with open("headers.txt", "w", encoding="utf-8") as f:
    for tag in found:
        text = tag.get_text(" ", strip=True)     # текст без HTML-тегів
        if text != "":
            line = f"{tag.name.upper()}: {text}"
            f.write(line + "\n")
            print(line)

print(f"\nЗнайдено заголовків: {len(found)}. Результат записано у headers.txt")
