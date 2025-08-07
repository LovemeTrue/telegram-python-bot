from datetime import datetime
from loader import bot
import time

DATE_FORMAT = "%Y.%m.%d"
path = 'logs/PrayerUnion.log'


# Хендлер открывает файл logs/bot.log и выводит все сообщения за указанную дату


@bot.message_handler(commands=["history"])
def show_logs(message):
    """
    Хендлер для получения логов по определенной дате.
    :param message:
    :return:
    """
    date = message.text.split(" ")[-1]
    try:
        date = datetime.strptime(date, DATE_FORMAT)
    except ValueError:
        bot.send_message(message.from_user.id, "Неверный формат даты. Пример: /history 2022.12.01")
        return
    with open(path, "r") as file:
        logs = file.readlines()

    filtered_logs = [date_log for date_log in logs if date.strftime(DATE_FORMAT) in date_log]

    if not filtered_logs:
        bot.send_message(message.from_user.id, "Нет логов за указанную дату.")
        return
    for log in filtered_logs:
        bot.send_message(message.from_user.id, log.strip())
        # ждем 0.5 сек перед каждой отправкой чтобы не словить ошибку 429.
        time.sleep(0.5)

