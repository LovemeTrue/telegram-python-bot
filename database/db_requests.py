# Модуль для организации запросов к DB в виде функций.
from typing import List

from ..database.db_tables import User
from ..database.db_tables import Church
from peewee import IntegrityError


def location_execute() -> List[str | str]:
    """
    Функция обращается к таблице Church, к значениям lat и lng через select.
    Сохраняет все найденные lat и lng в словарь через execute.
    :return: List[str | str] - список координат церквей в формате "долгота, широта"
    """
    query = Church.select(Church.lat, Church.lng)
    locations_selected = query.dicts().execute()  # получаем словарь с координатами церквей из всей БД

    church_locations = []
    if not locations_selected:
        raise ValueError("No churches in database.")
    else:
        for locations in locations_selected:
            church_locations.append(locations)  # добавляем координаты церкви в список
    church_locations = [f"{loc['lng']},{loc['lat']}" for loc in church_locations]

    return church_locations  # возвращаем список координат церквей в виде "долгота, широта" в формате str


location_execute()


def users_id_execute():
    """
    Функция берет все айди юзеров в БД и сохраняет найденные id в переменную через execute и возвращает данные.
    :return:
    """
    query = User.select(User.id)
    user_ids = query.dicts().execute()  # получаем словарь c айди всех юзеров из всей БД
    return [user['id'] for user in user_ids]  # возвращаем список айди всех юзеров в int


users_id_execute()


def delete_all_user_data():
    """
    Функция удаляет все данные пользователей из таблицы 'User'
    """
    try:
        User.delete().execute()
    except IntegrityError:
        print("Ошибка при удалении данных пользователей")


# Функция добавления данных о пользователе в БД.
def add_user_to_db(user_id: int,
                   name: str,
                   city: str,
                   church: str,
                   intention: str,
                   phone_num: str) -> None:
    """
    Функция добавляет данные о пользователе в таблицу 'User'
    :param user_id: int - ID юзера
    :param name: str - имя юзера
    :param city: str - фамилия юзера
    :param church: str - логин юзера
    :param intention: str - ID церкви в которой собрался юзер
    :param phone_num: str - телефонный номер юзера
    :return: None
    """
    try:
        user = User.create(
            user_id=user_id,
            name=name,
            city=city,
            church=church,
            intention=intention,
            phone_num=phone_num
        )
        user.save()
    except Exception or IntegrityError:
        print("Ошибка при добавлении пользователя в БД")