from peewee import SqliteDatabase, Model, AutoField, TextField, IntegerField, FloatField, DateField

db = SqliteDatabase('WeatherMap_dataBase.db')


class BaseModel(Model):
    class Meta:
        database = db


class Weather(BaseModel):
    id = AutoField()
    city = TextField()
    main = TextField()
    temp = FloatField()
    pressure = IntegerField()
    humidity = IntegerField()
    description = TextField()
    icon = TextField()
    date = DateField()


db.connect()
Weather.create_table()
