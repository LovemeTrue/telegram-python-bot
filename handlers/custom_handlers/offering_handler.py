from typing import List
from loader import bot
from logs.logguru import logging


@bot.message_handler(func=lambda message: message.text == "✝️Пожертвовать✝️")
def lovely_donate(message) -> List[float: float]:
    logging(message)
    if message.text == "✝️Пожертвовать✝️":
        # Отправляем пользователю информацию партнера и сайте служения.
        bot.send_message(
            message.from_user.id,
            "Мы рады, что Вы хотите помочь нам!\n"
            "Пожалуйста, перейдите по ссылке ниже для пожертвования:\n"
            "https://www.myfutureministry.com"
            "\n\nТакже, Вы можете пожертовать средства нашим партнерам:\n"
            "https://www.kcm.org\n"
            "https://www.jesusislord.com"
        )
        return
