# Вступ до комп'ютерних наук — лабораторні роботи (варіант 3)

## Відомості про студента
- **Прізвище та ініціали:** Васягін Р. М.
- **Група:** 1-8
- **Факультет:** ФІТ

## Про проєкт
Репозиторій містить лабораторні роботи з дисципліни «Вступ до комп'ютерних наук»
(мова Python, система контролю версій Git), виконані за варіантом №3.

**Тема індивідуального проєкту:** _впишіть тему, погоджену з викладачем_

## Структура
| Папка | Тема | Файли |
|---|---|---|
| `lab01_git` | Git і GitHub | `instruktsiia.md` |
| `lab02_setup` | Встановлення Python, VS Code | `instruktsiia.md`, `hello.py` |
| `lab03` | Введення і виведення даних | `task1_digits.py`, `task2_box.py` |
| `lab04` | Функції, бібліотека math | `task1_function.py`, `task2_expression.py` |
| `lab05` | Розгалуження | `task1_piecewise.py`, `task2_square.py` |
| `lab06` | Цикли та списки | `task1_for.py`, `task2_while.py`, `task3_list.py` |
| `lab07` | Рядки | `task1_pad.py`, `task2_random_rows.py` |
| `lab08` | Масиви (array, NumPy) | `task1_powers.py`, `task2_matrix.py` |
| `lab09` | Кортежі, множини, словники | `task1_tuple.py`, `task2_set.py`, `task3_dict.py` |
| `lab10` | Текстові файли | `task1_letters.py`, `task2_copy_r.py` |
| `lab11` | CSV і JSON | `task1_csv_ip.py`, `task2_json_elements.py` |
| `lab12` | Модулі | `task1_rows.py`, `task2_phones.py`, `pentagon.py`, `task3_main.py` |
| `lab13` | ООП | `task1_rock.py`, `triangle.py`, `task2_main.py` |
| `lab14` | Збір даних з веб-сторінок | `task1_headers.py`, `task2_holidays.py` |
| `lab15` | Віконні додатки (tkinter) | `task1_workers.py`, `task2_letters_gui.py` |
| `lab16` | Графіки (matplotlib) | `task1_plot.py`, `task2_hist.py` |
| `lab17` | Pandas | `task1_dataframe.py`, `task2_series.py` |

## Як запускати
Відкрийте папку лабораторної в терміналі й виконайте, наприклад:
```
cd lab03
python task1_digits.py
python task2_box.py 4 10
```
Для лаб 8, 14, 16, 17 потрібні бібліотеки:
```
pip install numpy requests beautifulsoup4 matplotlib pandas
```

## Примітки
- **Лаба 10:** `start.txt` містить тестовий український текст. Якщо викладач вимагає саме фрагмент книги — вставте у файл будь-який уривок і запустіть програму знову.
- **Лаба 11:** IP-адреси в `sites.csv` наведено як приклад: у реальних сайтів вони можуть змінюватися.
- **Лаба 14:** для роботи потрібен інтернет. Сайт `date.nager.at` переїхав на `nagerholidays.com`, тому програма пробує обидві адреси.
- **Лаба 15:** у методичці не вказано список віджетів для завдання 2, тому використано Label, Entry, Button, Text, Scrollbar і Frame.
- **Лаба 16:** для завдання 2 потрібен інтернет. Якщо сайт завантажує текст через JavaScript, деякі слова можуть показати 0.
- Програми лаб 10, 11, 15, 17 читають файли з **поточної папки**, тому запускайте їх, перейшовши в папку лаби (`cd lab10`).
