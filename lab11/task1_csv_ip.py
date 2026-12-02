# Лабораторна №11, завдання 1 (варіант 3)
# Зчитати з CSV-файла словник з даними «IP-адреса : URL-адреса сайта»
# і знайти назву сайта за IP-адресою.
# (IP-адреси у файлі sites.csv — приклад, у реальних сайтів вони можуть змінюватися.)

import csv
import os


def save_sites(filename, sites):
    """Записує словник {ip: url} у CSV-файл."""
    with open(filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ip", "url"])       # рядок заголовків
        for ip in sites:
            writer.writerow([ip, sites[ip]])


def read_sites(filename):
    """Зчитує CSV-файл і повертає словник {ip: url}."""
    sites = {}
    with open(filename, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)          # перший рядок файла — заголовки ip,url
        for row in reader:
            sites[row["ip"]] = row["url"]
    return sites


# якщо файла ще немає — створюємо його з кількома записами
if not os.path.exists("sites.csv"):
    save_sites("sites.csv", {"8.8.8.8": "dns.google", "1.1.1.1": "one.one.one.one"})

sites = read_sites("sites.csv")

print("Дані з файла sites.csv:")
for ip in sites:
    print(f"{ip:16} -> {sites[ip]}")

while True:
    ip = input("\nВведіть IP-адресу для пошуку (порожній рядок — вихід): ").strip()
    if ip == "":
        break
    if ip in sites:
        print("Сайт:", sites[ip])
    else:
        print("Сайт з такою IP-адресою не знайдено")
