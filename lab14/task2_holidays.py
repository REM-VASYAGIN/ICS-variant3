# Лабораторна №14, завдання 2 (варіант 3)
# Вивести список свят для конкретної країни з сайта https://date.nager.at
# і записати результат у файл holidays.txt.
#
# Сайт date.nager.at переїхав на nagerholidays.com, тому програма
# спочатку пробує стару адресу API, а якщо не вдалося — нову.
# Потрібна бібліотека:  pip install requests

import requests

country = input("Код країни (UA, PL, DE, US ...): ").strip().upper()
year = input("Рік (наприклад, 2026): ").strip()

urls = [
    f"https://date.nager.at/api/v3/PublicHolidays/{year}/{country}",   # стара адреса
    f"https://nagerholidays.com/api/v4/Holidays/{country}/{year}",     # нова адреса
]

holidays = None
for url in urls:
    try:
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            holidays = response.json()      # відповідь у форматі JSON -> список словників
            break
    except Exception as e:
        print("Не вдалося підключитися до", url, "-", e)

if holidays is None or len(holidays) == 0:
    print("Не вдалося отримати список свят. Перевірте код країни, рік та інтернет.")
else:
    with open("holidays.txt", "w", encoding="utf-8") as f:
        f.write(f"Свята: країна {country}, {year} рік\n")
        for h in holidays:
            # localName — назва мовою країни (є не в усіх версіях API)
            local = h.get("localName", "")
            line = f"{h['date']}  {h['name']}"
            if local and local != h["name"]:
                line = line + f" ({local})"
            print(line)
            f.write(line + "\n")
    print(f"\nУсього свят: {len(holidays)}. Результат записано у holidays.txt")
