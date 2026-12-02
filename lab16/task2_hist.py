# Лабораторна №16, завдання 2 (варіант 3)
# Вивести гістограму, яка показує, скільки разів на сайті prometheus.org.ua
# зустрічаються ключові слова «дистанційна», «курс», «програмування», «Python».
# Потрібні бібліотеки:  pip install requests beautifulsoup4 matplotlib

import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

URL = "https://prometheus.org.ua/"
keywords = ["дистанційна", "курс", "програмування", "Python"]

response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
response.encoding = "utf-8"

# беремо лише видимий текст сторінки (без HTML-тегів) і переводимо в нижній регістр
text = BeautifulSoup(response.text, "html.parser").get_text(" ").lower()

counts = []
for word in keywords:
    k = text.count(word.lower())     # рахуємо входження слова (і як частини слова: «курси» теж)
    counts.append(k)
    print(f"{word}: {k}")

plt.bar(keywords, counts, color="steelblue")
plt.title("Ключові слова на сайті prometheus.org.ua")
plt.xlabel("Ключове слово")
plt.ylabel("Кількість")
for i in range(len(counts)):         # підписи значень над стовпчиками
    plt.text(i, counts[i], str(counts[i]), ha="center", va="bottom")

plt.savefig("keywords.png")
plt.show()
