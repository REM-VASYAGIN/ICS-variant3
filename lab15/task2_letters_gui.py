# Лабораторна №15, завдання 2 (варіант 3)
# Екранний додаток, який обчислює кількість кожної з літер англійського
# алфавіту у файлі input.txt.
# Віджети: Label (підписи), Entry (ім'я файла), Button (запуск), Text (результат),
# Scrollbar (прокрутка результату).

import string
from tkinter import *


def count_letters():
    filename = entry_file.get().strip()
    text_result.delete("1.0", END)            # очищаємо поле результату
    try:
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read().lower()
    except FileNotFoundError:
        text_result.insert(END, f"Файл {filename} не знайдено")
        return

    total = 0
    for letter in string.ascii_lowercase:     # a, b, c, ... z
        k = text.count(letter)
        total += k
        text_result.insert(END, f"{letter}: {k}\n")
    label_total.config(text=f"Усього англійських літер: {total}")


window = Tk()
window.title("Підрахунок літер")
window.geometry("360x480")

Label(window, text="Файл:").pack(pady=5)

entry_file = Entry(window, width=30)
entry_file.insert(0, "input.txt")
entry_file.pack()

Button(window, text="Підрахувати літери", command=count_letters).pack(pady=8)

label_total = Label(window, text="")
label_total.pack()

frame = Frame(window)
frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

scroll = Scrollbar(frame)
scroll.pack(side=RIGHT, fill=Y)

text_result = Text(frame, width=30, height=20, yscrollcommand=scroll.set)
text_result.pack(side=LEFT, fill=BOTH, expand=True)
scroll.config(command=text_result.yview)

window.mainloop()
