import re
from database.db_requests import *
from peewee import IntegrityError
from logs.logguru import logging
from states.contact_information import UserInfoState
from telebot.types import Message
from database.db_tables import User
from loader import bot


@bot.message_handler(commands=['registration'])
def survey(message: Message, existing_ids: List[int] = users_id_execute()) -> None:
    """
    Хендлер для команды /registration
    Функция проверяет если ли юзер в базе и корректирует дальнейшую логику сообщений.
    :param message: da
    :param existing_ids:  ID юзеров из БД
    :return: None
    """
    user_id = message.from_user.id
    bot.set_state(message.from_user.id, UserInfoState.name, message.chat.id)
    # user_exist = User.select().where(User.id == user_id)
    for ids in existing_ids:
        if ids == user_id:
            bot.send_message(message.chat.id, f"Здравствуйте, {message.from_user.username}! \n"
                                              f"\nЭтот бот создан для помощи в создании и организации молитвенных групп."
                                              f" Там где двое или трое собрались во Имя Мое — там Я по среди них.\n"
                                              f"\nМы верим, что такие группы являются "
                                              f"стратегической необходимостью в Теле Христа.\n"
                                              f"\nМы рады видеть Вас снова, Ваши данные уже были записаны! ")
            logging(message)
            # Состояние в котором бот не воспринимает текст от юзера.
            bot.set_state(message.from_user.id, UserInfoState.finish, message.chat.id)
            return
    else:
        bot.send_message(message.chat.id, f"Здравствуйте, {message.from_user.username}! \n"
                                          f"\nЭтот бот создан для помощи в создании и организации молитвенных групп.\n"
                                          f"Там где двое или трое собрались во Имя Мое — там Я по среди них."
                                          f"\nМы верим, что такие группы являются "
                                          f"стратегической необходимостью в Теле Христа.\n"
                                          f"Чтобы создать или вступить в молитвенную группу, "
                                          f"просим Вас предоставить следующую информацию.\n"
                                          f"\nНапишите, пожалуйста, Ваше имя")


@bot.message_handler(state=UserInfoState.name)
def get_name(message: Message) -> None:
    """
    Хендлер для получения имени пользователя.
    :param message:
    :return:
    """
    if message.text.isalpha():
        bot.send_message(message.from_user.id, f"Благодарим Вас, "
                                               f"теперь Введите свой город")
        logging(message)  # логируем сообщения от юзера
        bot.set_state(message.from_user.id, UserInfoState.city, message.chat.id)
        # записываем информацию через контекстный менеджер
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['name'] = message.text
    else:
        bot.send_message(message.from_user.id, "Имя не может содержать цифры")


@bot.message_handler(state=UserInfoState.city)
def get_city(message: Message) -> None:
    """
    Хендлер для получения города проживания пользователя.
    :param message:
    :return:
    """
    bot.send_message(message.from_user.id, f"Какую церковь посещаете?"
                                           f"(напишите «нет», если в данный момент не посещаете)")
    bot.set_state(message.from_user.id, UserInfoState.church, message.chat.id)
    # записываем информацию через контекстный менеджер
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['city'] = message.text


@bot.message_handler(state=UserInfoState.church)
def get_church(message: Message) -> None:
    """
    Хендлер для получения Церкви посещаемой пользователем.
    :param message:
    :return:
    """
    bot.send_message(message.from_user.id,
                     "Если Вы хотите создать группу — напишите «создать», если вступить — «вступить»")
    bot.set_state(message.from_user.id, UserInfoState.intention, message.chat.id)
    # записываем информацию через контекстный менеджер
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['church'] = message.text


@bot.message_handler(state=UserInfoState.intention)
def get_intention(message: Message) -> None:
    """
    Хендлер для получения цели (создать/вступить) пользователя.
    :param message:
    :return:
    """
    bot.send_message(message.from_user.id,
                     "Укажите Ваш номер телефона:", )
    bot.set_state(message.from_user.id, UserInfoState.phone_num, message.chat.id)
    # записываем информацию через контекстный менеджер
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['intention'] = message.text


@bot.message_handler(state=UserInfoState.phone_num)
def get_phone_num(message: Message) -> None:
    """
    Хендлер для получения номера телефона пользователя.
    :param message:
    :return:
    """
    user_id = message.from_user.id
    # Проверяем корректность номера телефона через регулярное выражение. Если номер корректен - сохраняем его в БД.
    # В противном случае - выводим уведомление о неверном формате.
    result = re.match(r'^(\+7|7|8)?[\s\-]?\(?[489][0-9]{2}\)?[\s\-]?'
                      r'[0-9]{3}[\s\-]?[0-9]{2}[\s\-]?[0-9]{2}$', message.text)
    if result:
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['phone_num'] = message.text
    else:
        bot.reply_to(message, "Неверный формат номера телефона!")
    try:
        # Создаем запись в таблице User.
        user = User.create(
            id=user_id,
            name=data['name'],
            city=data['city'],
            church=data['church'],
            intention=data['intention'],
            phone_num=data['phone_num']
        )
        user.save()
        bot.send_message(message.from_user.id, "Спасибо за прохождение опроса!")
        bot.set_state(message.from_user.id, message.chat.id)
    except IntegrityError:
        bot.reply_to(message, "Рады снова Вас видеть!")

