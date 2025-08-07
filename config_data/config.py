import os
from dotenv import load_dotenv, find_dotenv

if not find_dotenv():
    exit("Переменные окружения не загружены т.к отсутствует файл .env")
else:
    load_dotenv()

DATE_FORMAT = "%d.%m.%Y"\

BOT_TOKEN = os.getenv("BOT_TOKEN")
STATIC_API_KEY = os.getenv("STATIC_API_KEY")

DEFAULT_COMMANDS = (
    ("hello_world", "Инфо для куратора"),
    ("registration", "Найти/создать группу"),
    ("help", "Вывести справку о командах"),
    ("history", "Вывести историю сообщений по определенной дате, например: /history 2024.09.24"),
    ("churches_map", "Тело Христа на карте"),
)
