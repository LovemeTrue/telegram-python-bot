from telebot.types import Message
from loader import bot
from logs.logguru import logging


# Handshake handler.
# Реагирует на команду /hello_world и на текст
# «Привет» (необходимо сообщить проверяющему куратору имя вашего бота для тестирования).
@bot.message_handler(commands=["hello_world"], func=lambda message: message.text)
def start_message(message: Message) -> None:
    bot.send_message(message.from_user.id, "Приветствую, уважаемый куратор!")
    logging(message)  # логируем сообщения юзера


@bot.message_handler(func=lambda message: message.text == "Привет")
def echo_message(message: Message):
    if message.text == 'Привет':
        bot.send_message(message.from_user.id, f"Имя этого чудного бота: {bot.get_me().username}")
        logging(message) # логируем сообщения юзера
