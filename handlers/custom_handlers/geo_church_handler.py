from api.yandex_requests import *
from keyboards.reply.geo_church_buttons import reply_buttons
from loader import bot
from logs.logguru import logging


@bot.message_handler(commands=["churches_map"])
def start_message(message) -> None:
    logging(message)  # логируем сообщения от юзера
    """Отправляем сообщение с кнопками для выбора церкви."""
    bot.send_message(
        message.from_user.id,
        "В этом меню, Вы можете увидеть церкви на карте города!!",
        reply_markup=reply_buttons()
    )


@bot.message_handler(func=lambda message: message.text == "✝️Карта Тела Христа✝️")
def show_all_churches(message,
                      map_link: str = churches_info()[0],
                      api_response: Response = churches_info()[1]) -> List[float: float]:
    """
    Хендлер, обрабатывающий нажатие кнопки "Карта Тела Христа".
    Присылает пользователю ссылку на карту Google с координатами из БД.
    Функция для получения lat и lng всех объектов в БД
    :return: None
    """
    bot.send_message(message.from_user.id, f"Тело Христа на карте:\n"
                                           f"{map_link}")

    # проверяем статус ответа
    if api_response.status_code == 200:
        # получаем картинку если ответ положительный
        img = api_response.content
        # отправляем картинку в сообщении
        bot.send_photo(message.from_user.id, img)
        bot.send_message(message.from_user.id, "Тестовое взаимодействие с API Яндекс.")
        logging(message)  # логируем сообщения от юзера
    else:
        bot.send_message(message.from_user.id, "Ошибка при получении карты.")
        print(api_response.status_code, api_response.text)
