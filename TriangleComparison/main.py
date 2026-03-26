import json
import os
from triangle_utils import is_valid_triangle, triangle_area, get_message

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "MyData")

def load_data():
    """Спроба завантажити дані з файлу. Повертає (sides1, sides2, lang) або None."""
    if not os.path.exists(DATA_FILE):
        return None
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)

        sides1 = data.get("sides1")
        sides2 = data.get("sides2")
        lang = data.get("language")
        if not (sides1 and sides2 and lang and len(sides1)==3 and len(sides2)==3):
            return None

        if not (is_valid_triangle(*sides1) and is_valid_triangle(*sides2)):
            return None
        return sides1, sides2, lang
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        return None

def save_data(sides1, sides2, lang):
    """Зберігає дані у файл."""
    data = {
        "sides1": sides1,
        "sides2": sides2,
        "language": lang
    }
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def input_sides(prompt):
    """Запитує три числа, розділених комами або пробілами."""
    while True:
        raw = input(prompt)

        parts = raw.replace(',', ' ').split()
        if len(parts) != 3:
            print("Потрібно ввести три числа (наприклад: 4,5,6 або 4 5 6).")
            continue
        try:
            sides = tuple(map(float, parts))
            if all(s > 0 for s in sides):
                return sides
            else:
                print("Сторони повинні бути додатними числами.")
        except ValueError:
            print("Некоректний формат чисел.")

def main():
    data = load_data()
    if data is None:

        print(get_message("uk", "invalid_data"))
        sides1 = input_sides(get_message("uk", "enter_first"))
        sides2 = input_sides(get_message("uk", "enter_second"))
        lang = input(get_message("uk", "enter_lang")).strip().lower()
        if lang not in ["uk", "en"]:
            lang = "uk"
        save_data(sides1, sides2, lang)
        print(get_message(lang, "saved").format(DATA_FILE))
    else:
        sides1, sides2, lang = data

        area1 = triangle_area(*sides1)
        area2 = triangle_area(*sides2)

        print(f"{get_message(lang, 'lang')}")
        print(f"{get_message(lang, 'first_sides')}{', '.join(map(str, sides1))}")
        print(f"{get_message(lang, 'second_sides')}{', '.join(map(str, sides2))}")
        print(get_message(lang, "area1").format(area1))
        print(get_message(lang, "area2").format(area2))
        
        if area1 > area2:
            print(get_message(lang, "first_larger"))
        elif area2 > area1:
            print(get_message(lang, "second_larger"))
        else:
            print(get_message(lang, "equal"))

if __name__ == "__main__":
    main()
