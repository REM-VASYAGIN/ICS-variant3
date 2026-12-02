# Лабораторна №16, завдання 1 (варіант 3)
# Зобразити графік функції y = 0.3x^2 + |x|, x ∈ [-10; 10].
# Тип лінії — штрихпунктирна, колір — зелений. Зберегти у файл function.png.
# Потрібні бібліотеки:  pip install numpy matplotlib

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 10, 400)        # 400 точок на відрізку [-10; 10]
y = 0.3 * x ** 2 + np.abs(x)

plt.plot(x, y, linestyle="-.", color="green", label="y = 0.3x² + |x|")  # "-." — штрихпунктир
plt.title("Графік функції y = 0.3x² + |x|")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.legend()

plt.savefig("function.png")          # спочатку зберігаємо, потім показуємо
plt.show()
