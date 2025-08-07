from telebot.types import Message
# noinspection PyUnresolvedReferences
from loader import bot


# Эхо хендлер, куда летят текстовые сообщения без указанного состояния
@bot.message_handler(state=None)
def bot_echo(message: Message):
    bot.reply_to(
        message, "Эта команда/кнопка без состояния или фильтра.\n"
                 "Для получения информация о командах бота, отправьте команду: /help"
    )