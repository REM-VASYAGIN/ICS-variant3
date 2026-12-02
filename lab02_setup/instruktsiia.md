# Лабораторна робота №2. Встановлення Python, IDLE і VS Code

## 1. Встановити Python
1. Відкрийте https://www.python.org/downloads/ і завантажте останню версію для Windows.
2. Запустіть інсталятор. **Обов'язково постав галочку «Add python.exe to PATH»** внизу першого вікна.
3. Натисніть **Install Now**.
4. Перевірте в `cmd`:
```
python --version
```

## 2. Перевірити IDLE
Пуск → введіть `IDLE` → відкрийте. У вікні наберіть:
```
print("Привіт, Python!")
```
і натисніть Enter — має з'явитися текст. Також можна відкрити файл `hello.py`
(File → Open) і запустити його клавішею **F5**.

## 3. Встановити VS Code
Завантажте з https://code.visualstudio.com/download і встановіть
(можна поставити галочки «Add to PATH» і «Open with Code»).

## 4. Встановити Anaconda
Завантажте з https://www.anaconda.com/download і встановіть з параметрами за замовчуванням.

## 5. Налаштувати плагіни VS Code для Python
1. Відкрийте VS Code → зліва іконка **Extensions** (чотири квадратики) або `Ctrl+Shift+X`.
2. Знайдіть і встановіть **Python** (від Microsoft) — разом з ним встановиться **Pylance**.
3. За бажанням: **Jupyter** (від Microsoft).
4. File → Open Folder → виберіть папку `ICS-1234567`.
5. Відкрийте `lab02_setup/hello.py` і натисніть ▶ (Run) у правому верхньому куті.
