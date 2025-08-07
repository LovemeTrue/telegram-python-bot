from telebot.types import Message
from config_data.config import DEFAULT_COMMANDS
from loader import bot
from logs.logguru import logging


@bot.message_handler(commands=['help'])
def bot_help(message: Message):
    """Отправляет информацию о доступных командах бота."""
    text = [f"/{command} - {desk}" for command, desk in DEFAULT_COMMANDS]
    bot.reply_to(message, "\n".join(text))
    logging(message)  # логируем сообщения от юзера
