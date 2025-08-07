from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def reply_buttons():
    """
    Функция, содержащая объекты реплай кнопок.
    :return:
    """
    whole_map_button = KeyboardButton(
        text="✝️Карта Тела Христа✝️",
    )

    donate = KeyboardButton(
        text="✝️Пожертвовать✝️",
    )
    keyboard_markup = ReplyKeyboardMarkup(resize_keyboard=True)  # Создаём объект клавиатуры.
    keyboard_markup.add(whole_map_button, donate)
    # Возвращаем созданную клавиатуру.
    return keyboard_markup