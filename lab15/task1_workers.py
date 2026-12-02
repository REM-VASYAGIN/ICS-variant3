# Лабораторна №15, завдання 1 (варіант 3)
# Файл firms.json містить словник з кількістю робітників будівельних фірм.
# Віконна програма виводить чисельність робітників фірми, назву якої задав користувач.
# Вікно: ширина 450, висота 280, колір тла — жовтий. Менеджер геометрії grid().

import json
from tkinter import *

with open("firms.json", "r", encoding="utf-8") as f:
    firms = json.load(f)


def show_workers():
    name = entry_name.get().strip()
    if name in firms:
        label_result.config(text=f"Фірма «{name}»: {firms[name]} робітників")
    else:
        label_result.config(text="Такої фірми у файлі немає")


window = Tk()
window.title("Будівельні фірми")
window.geometry("450x280")
window.config(bg="yellow")

label_title = Label(window, text="Введіть назву фірми:", bg="yellow", font=("Arial", 12))
label_title.grid(row=0, column=0, padx=10, pady=15, sticky="w")

entry_name = Entry(window, width=25, font=("Arial", 12))
entry_name.grid(row=0, column=1, padx=10, pady=15)

button = Button(window, text="Показати", font=("Arial", 12), command=show_workers)
button.grid(row=1, column=0, columnspan=2, pady=5)

label_result = Label(window, text="", bg="yellow", font=("Arial", 12, "bold"))
label_result.grid(row=2, column=0, columnspan=2, pady=15)

# підказка: список усіх фірм з файла
label_list = Label(window, text="Фірми у файлі: " + ", ".join(firms),
                   bg="yellow", wraplength=420, justify="left")
label_list.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

window.mainloop()
