import math

messages = {
    "uk": {
        "enter_first": "Введіть величини сторін першого трикутника (a1, b1, c1): ",
        "enter_second": "Введіть величини сторін другого трикутника (a2, b2, c2): ",
        "enter_lang": "Введіть мову інтерфейсу: ",
        "saved": "Дані збережено в файл {}",
        "lang": "Українська",
        "first_sides": "Величини сторін першого трикутника (a1, b1, c1): ",
        "second_sides": "Величини сторін другого трикутника (a2, b2, c2): ",
        "area1": "Площа першого трикутника: {:.2f}",
        "area2": "Площа другого трикутника: {:.2f}",
        "first_larger": "Площа першого трикутника більше другого.",
        "second_larger": "Площа другого трикутника більше першого.",
        "equal": "Площі трикутників рівні.",
        "invalid_data": "Помилка: некоректні дані у файлі. Будь ласка, введіть нові значення."
    },
    "en": {
        "enter_first": "Enter sides of the first triangle (a1, b1, c1): ",
        "enter_second": "Enter sides of the second triangle (a2, b2, c2): ",
        "enter_lang": "Enter interface language: ",
        "saved": "Data saved to file {}",
        "lang": "English",
        "first_sides": "Sides of the first triangle (a1, b1, c1): ",
        "second_sides": "Sides of the second triangle (a2, b2, c2): ",
        "area1": "Area of first triangle: {:.2f}",
        "area2": "Area of second triangle: {:.2f}",
        "first_larger": "Area of first triangle is larger than second.",
        "second_larger": "Area of second triangle is larger than first.",
        "equal": "Areas of triangles are equal.",
        "invalid_data": "Error: invalid data in file. Please enter new values."
    }
}

def is_valid_triangle(a, b, c):
    return a + b > c and a + c > b and b + c > a

def triangle_area(a, b, c):
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))

def get_message(lang, key):

    if lang not in messages:
        lang = "uk"
    return messages[lang].get(key, f"[{key}]")