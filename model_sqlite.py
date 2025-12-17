import sqlite3

connection = sqlite3.connect('weather_map_sqlite.db')

cursor = connection.cursor()

cursor.execute(
    '''
        create table if not exists weather (
            id integer primary key AUTOINCREMENT,
            city text not null,
            main text not null,
            temp float,
            pressure integer,
            humidity integer,
            description text not null,
            icon text not null,
            date date    
        )
            ''')


connection.commit()
connection.close()


class Cr:
    def insert_weather(city, main, temp, pressure, humidity, description, icon, date):
        connection = sqlite3.connect('weather_map_sqlite.db')
        cursor = connection.cursor()
        cursor.execute(
            '''
            INSERT INTO Weather (city, main, temp, pressure, humidity, description, icon, date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''',
            (city, main, temp, pressure, humidity, description, icon, date)
        )
        connection.commit()
        connection.close()

    def get_last_weather():
        connection = sqlite3.connect('weather_map_sqlite.db')
        connection.row_factory = sqlite3.Row
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM Weather ORDER BY id DESC LIMIT 1"
        )
        row = cursor.fetchone()
        connection.close()

        if row:
            return dict(row)
        return None
