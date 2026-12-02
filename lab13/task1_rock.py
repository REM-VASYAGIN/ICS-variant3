# Лабораторна №13, завдання 1 (варіант 3)
# Список об'єктів класу ROCK (гора).
# Властивості: назва, висота над рівнем моря, континент, країна.
# Методи: конструктор класу, зміна висоти.
# Операції над списком: додавання, вилучення, сортування за назвою.


class ROCK:
    def __init__(self, name, height, continent, country):
        """Конструктор класу: задає властивості об'єкта."""
        self.name = name
        self.height = height
        self.continent = continent
        self.country = country

    def set_height(self, new_height):
        """Зміна висоти гори."""
        self.height = new_height

    def show(self):
        print(f"{self.name:15} {self.height:6} м   {self.continent:16} {self.country}")


# порядок українського алфавіту для правильного сортування (і, ї, є, ґ)
ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"


def ua_key(rock):
    return [ALPHABET.index(ch) if ch in ALPHABET else 100 for ch in rock.name.lower()]


def show_all(rocks):
    if len(rocks) == 0:
        print("Список порожній")
    for r in rocks:
        r.show()


def find(rocks, name):
    """Повертає гору з такою назвою або None, якщо її немає."""
    for r in rocks:
        if r.name.lower() == name.lower():
            return r
    return None


# початковий список гір
rocks = [
    ROCK("Говерла", 2061, "Європа", "Україна"),
    ROCK("Кіліманджаро", 5895, "Африка", "Танзанія"),
    ROCK("Аконкагуа", 6961, "Південна Америка", "Аргентина"),
    ROCK("Монблан", 4806, "Європа", "Франція/Італія"),
    ROCK("Еверест", 8849, "Азія", "Непал/Китай"),
]

while True:
    print("\n1 - показати список   2 - додати гору   3 - вилучити гору")
    print("4 - сортувати за назвою   5 - змінити висоту   0 - вихід")
    choice = input("Ваш вибір: ").strip()

    if choice == "1":
        show_all(rocks)

    elif choice == "2":
        name = input("Назва: ")
        height = int(input("Висота над рівнем моря, м: "))
        continent = input("Континент: ")
        country = input("Країна: ")
        rocks.append(ROCK(name, height, continent, country))
        print("Гору додано")

    elif choice == "3":
        r = find(rocks, input("Назва гори, яку треба вилучити: "))
        if r is None:
            print("Такої гори немає в списку")
        else:
            rocks.remove(r)
            print("Гору вилучено")

    elif choice == "4":
        rocks.sort(key=ua_key)
        print("Список відсортовано за назвою:")
        show_all(rocks)

    elif choice == "5":
        r = find(rocks, input("Назва гори: "))
        if r is None:
            print("Такої гори немає в списку")
        else:
            r.set_height(int(input("Нова висота, м: ")))
            print("Висоту змінено:")
            r.show()

    elif choice == "0":
        break

    else:
        print("Невідома команда")
