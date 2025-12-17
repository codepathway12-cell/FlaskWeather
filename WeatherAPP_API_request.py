import requests


def api_request(url, params):
    return requests.get(url=url, params=params).json()


def weatherData(city):
    url = 'https://api.openweathermap.org/data/2.5/weather'

    params = {
        'q': city,
        'appid': '6ad934a76186d5d2fb596a8e925a0cae',
        'units': 'metric'
    }

    return api_request(url=url, params=params)
