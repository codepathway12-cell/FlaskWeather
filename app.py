from model import Weather
from module import WeatherAPI
from flask import Flask, render_template, request
import secrets

app = Flask(__name__, template_folder='templates')
app.secret_key = secrets.token_hex(32)


@app.route('/', methods=['POST', 'GET'])
def index():
    if request.method == 'POST':
        try:
            city = request.form.get('city')
            model = ''  # for using sqlite3 use '' and for using peewee ORM use Weather
            w1 = WeatherAPI(city=city, model=model)
            w1.add_dataTo_database()
            if model != '':
                data = w1.sql_last_row().__data__
            else:
                data = w1.sql_last_row()
            return render_template('index.jinja', data=data)
        except Exception as error:
            return render_template('error.jinja', error='...')
    return render_template('index.jinja')


@app.route('/keyError/detail/<error>')
def error(error):
    return render_template('keyError.jinja', error=error)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001, debug=True)
