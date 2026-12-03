"""Actuele temperatuur in Utrecht via Open-Meteo (internet vereist)."""
import json
from urllib.request import urlopen
from urllib.error import URLError

URL = ('https://api.open-meteo.com/v1/forecast?latitude=52.09&longitude=5.12'
       '&current=temperature_2m,relative_humidity_2m,wind_speed_10m'
       '&wind_speed_unit=ms&timezone=Europe%2FAmsterdam')


def live_weer():
    try:
        with urlopen(URL, timeout=8) as antwoord:
            gegevens = json.load(antwoord)
        nu = gegevens['current']
        print(f"\nActueel weer Utrecht ({nu['time']}):")
        print(f"Temperatuur: {nu['temperature_2m']} °C")
        print(f"Luchtvochtigheid: {nu['relative_humidity_2m']}%")
        print(f"Windsnelheid: {nu['wind_speed_10m']} m/s\n")
    except (URLError, TimeoutError, ValueError, KeyError, OSError) as fout:
        print(f'Weergegevens tijdelijk niet beschikbaar: {fout}')
