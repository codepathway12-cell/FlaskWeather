from WeatherAPP_API_request import weatherData
import datetime
from peewee import DoesNotExist
from model_sqlite import Cr


class WeatherAPI:
    def __init__(self, city, model=''):
        self.city = city
        self.model = model

    def add_dataTo_database(self):
        date = datetime.datetime.today()
        info = weatherData(self.city)
        data = {
            'city': self.city,
            'main': info['weather'][0]['main'],
            'temp': info['main']['temp'],
            'pressure': info['main']['pressure'],
            'humidity': info['main']['humidity'],
            'description': info['weather'][0]['description'],
            'icon': info['weather'][0]['icon'],
            'date': date
        }
        if self.model != '':
            self.model.create(**data)
        else:
            Cr.insert_weather(**data)

    def sql_last_row(self):
        try:
            if self.model != '':
                ids = [self.model.id for self.model in self.model.select()]
                return self.model.get_by_id(max(ids))
            else:
                print(Cr.get_last_weather())
                return Cr.get_last_weather()
        except DoesNotExist:
            print("No Weather record Found")
