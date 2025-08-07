from typing import Any, Tuple
from requests import get, Response
from config_data.config import STATIC_API_KEY
from database.db_requests import *


def churches_info() -> Tuple[Any, Response]:
    """
    Возвращает ссылку на Yandex Maps с церквями из БД
    И картинку в качестве тестового взаимодействия с API Yandex.
    return: Tuple[Any | Response]
    """
    map_link = (f"https://yandex.ru/maps/?ll=30.352710,59.931879&pt="
                f"{location_execute()[0]}~"
                f"{location_execute()[1]}~"
                f"{location_execute()[2]}&z=11.5&l=map")

    api_response = get(f"https://static-maps.yandex.ru/v1?lang=ru_RU&ll"
                       f"={location_execute()[2]}&spn=0.016457,0.00619&theme=dark"
                       f"&size=500,350"
                       f"&apikey={STATIC_API_KEY}"
                       )
    return map_link, api_response


churches_info()
