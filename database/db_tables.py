# Модуль для организации таблиц через классы peewee + SqliteDatabase
from datetime import datetime
from peewee import SqliteDatabase, Model, CharField, IntegerField, FloatField, IntegrityError
from ..config_data.config import DATE_FORMAT

MY_DB = "database/PrayerUnion.db"
db = SqliteDatabase(MY_DB)


class BaseModel(Model):
    class Meta:
        database = db


class User(BaseModel):
    """
    Класс User наследуемый от BaseModel который хранит данные о юзере.
    """
    id = IntegerField()
    name = CharField()
    city = CharField()
    church = CharField()
    intention = CharField()
    phone_num = IntegerField()
    date_created = CharField(default=lambda: f"{datetime.now():{DATE_FORMAT}}")

    # Дата создания записи в формате dd.mm.yyyy

    def __str__(self):
        return f"ID: {self.id}, Name: {self.name}, City: {self.city}, Church: {self.church}, " \
               f"Intention: {self.intention}, Phone number: {self.phone_num}" \
               f"Date created: {self.date_created}"


def create_user_models():
    """
    Функция для создания таблицы User в БД
    :return: None
    """
    db.create_tables(BaseModel.__subclasses__())


class Church(BaseModel):
    id = IntegerField()
    church = CharField()
    pastor = CharField()
    address = CharField()
    lat = FloatField()
    lng = FloatField()
    date_created = CharField(default=lambda: f"{datetime.now():{DATE_FORMAT}}")

    # Дата создания записи в формате dd.mm.yyyy

    def __str__(self):
        return (f"Церковь: {self.church},"
                f"Пастор: {self.pastor},"
                f"Адрес: {self.address}, "
                f"Широта: {self.lat}"
                f"Долгота: {self.lng},"
                f"Дата создания: {self.date_created}")


def create_maps_models():
    db.create_tables(BaseModel.__subclasses__())


def add_church_one() -> None:
    """
    Функция для добавления данных в БД
    Данные будет собирать администратор бота и сайта и будет, разработчик будет вносить данные в базу через функцию.
    :return: None
    """
    for _ in range(3):
        try:
            church_id = int(input("Введите ID Церкви: "))
            church_name = str(input("Введите название церкви: "))
            church_pastor = str(input("Введите имя пастора: "))
            church_address = input("Введите адрес церкви: ")
            lat = float(input("Введите широту церкви: "))
            lng = float(input("Введите долготу церкви: "))
            # Добавляем в БД новую церковь с указанными данными.
            # Проверяем есть ли такой айди через try и Integrity
            church_info = Church.create(id=church_id,
                                        church=church_name,
                                        pastor=church_pastor,
                                        address=church_address,
                                        lat=lat,
                                        lng=lng)
            db.commit()
            church_info.save()
        except Exception or IntegrityError as e:
            print(f"Ошибка при добавлении церкви: {str(e)}")

# # Функция для удаления записи из БД по ID церкви.
# def delete_church_by_id(church_id: int):
#     try:
#         Church.delete().where(Church.id == church_id).execute()
#         db.commit()
#         print("Запись удалена из БД.")
#     except Exception as e:
#         print(f"Ошибка при удалении церкви: {str(e)}")
