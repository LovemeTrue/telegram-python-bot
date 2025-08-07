from telebot.handler_backends import State, StatesGroup


class UserInfoState(StatesGroup):
    name = State()
    city = State()
    church = State()
    intention = State()
    phone_num = State()
    finish = State()
    geo_location = State()