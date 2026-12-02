# Лабораторна №17, завдання 1 (варіант 3)
# Файл cars.csv містить кількість автомобілів, проданих 4 фірмами за 2 місяці.
# Зчитати дані в DataFrame, доповнити даними за 3 місяці (вводить користувач)
# і записати в інший CSV-файл.
# Потрібна бібліотека:  pip install pandas

import pandas as pd

df = pd.read_csv("cars.csv", encoding="utf-8")
print("Дані з файла cars.csv:")
print(df)

new_months = ["Березень", "Квітень", "Травень"]

for month in new_months:
    values = []
    print(f"\nВведіть продажі за {month}:")
    for firm in df["Фірма"]:
        values.append(int(input(f"  {firm}: ")))
    df[month] = values               # додаємо новий стовпчик у таблицю

print("\nОновлена таблиця:")
print(df)

df.to_csv("cars_all.csv", index=False, encoding="utf-8-sig")   # utf-8-sig — щоб Excel показав кирилицю
print("Результат записано у файл cars_all.csv")
