import requests


def get_weather(city):
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search" # URL для поиска города возращающий координаты города (широту и долготу)

    geocoding_params = { # формируем параметры запроса для поиска города
        "name": city,
        "count": 1,
        "language": "ru",
        "format": "json"
    }

    response = requests.get( # отправляем GET-запрос на адрес с указанными параметрами и ждёт не больше 10 секунд
        geocoding_url,
        params=geocoding_params,
        timeout=10
    )

    response.raise_for_status() # проверяем успешность запроса и потом получаем данные в формате JSON
    location_data = response.json()

    if not location_data.get("results"): # проверка на наличие результатов
        raise ValueError("Город не найден")

    location = location_data["results"][0] # достаем координаты города из результатов поиска и достаем широту, долготу и название города

    latitude = location["latitude"]
    longitude = location["longitude"]
    city_name = location["name"]

    weather_url = "https://api.open-meteo.com/v1/forecast" # делаем запрос на получение текущей погоды по координатам города

    weather_params = { # параметры запроса для дальнейшего получения погоды по координатам города
        "latitude": latitude,
        "longitude": longitude,
        "current": [ # просим вернуть данные о погоде в текущий момент времени, включая температуру, влажность и скорость ветра
            "temperature_2m",
            "relative_humidity_2m",
            "wind_speed_10m"
        ]
    }

    response = requests.get( # запрос на получение текущей погоды
        weather_url,
        params=weather_params,
        timeout=10
    )

    response.raise_for_status() # проверка успешности запроса 
    weather_data = response.json()

    current = weather_data["current"] # возращаем словарь с данными о погоде

    return { # возращаем результат запроса в виде словаря
        "city": city_name,
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"]
    }
