import json
import csv
import pickle
import urllib.request
from datetime import datetime
from enum import Enum
from dataclasses import dataclass

class PrecipitationType(Enum):
    RAIN = "Дощ 🌧️"
    SNOW = "Сніг ❄️"
    CLEAR = "Ясно ☀️"

@dataclass
class WeatherRecord:
    date: datetime
    temperature: float
    precipitation: PrecipitationType

    def __str__(self):
        return f"{self.date.strftime('%d.%m.%Y %H:%M')} | {self.temperature}°C | {self.precipitation.value}"

class MeteoStation:
    def __init__(self):
        self._records = []
        self.config = {}

    def load_config(self, filepath="config.json"):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
        except FileNotFoundError:
            pass

    def save_system_state(self, filepath="meteo_backup.pkl"):
        with open(filepath, 'wb') as f:
            pickle.dump(self._records, f)
        print("[System] 💾 Стан системи успішно законсервовано (pickle).")

    def load_system_state(self, filepath="meteo_backup.pkl"):
        try:
            with open(filepath, 'rb') as f:
                self._records = pickle.load(f)
        except FileNotFoundError:
            pass

    def export_csv_report(self, filepath="weather_export.csv"):
        with open(filepath, 'w', newline='', encoding='utf-16') as f:
            writer = csv.writer(f, delimiter='\t')
            writer.writerow(['Дата', 'Температура (°C)', 'Опади'])
            for r in self._records:
                writer.writerow([r.date.strftime("%d.%m.%Y"), r.temperature, r.precipitation.name])
        print(f"[System] 📊 Звіт експортовано у {filepath}")

    def add_record(self, record: WeatherRecord):
        self._records.append(record)

    def get_all_records(self):
        return self._records

    def fetch_live_weather(self, lat=49.2328, lon=28.481):
        """Отримує реальні дані погоди за координатами через Open-Meteo API"""
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        req = urllib.request.urlopen(url)
        data = json.loads(req.read())
        temp = data["current_weather"]["temperature"]
        code = data["current_weather"]["weathercode"]
        
        # Спрощена конвертація кодів WMO у наші типи опадів
        if code in [71, 73, 75, 77, 85, 86]:
            precip = PrecipitationType.SNOW
        elif code in [51, 53, 55, 61, 63, 65, 80, 81, 82]:
            precip = PrecipitationType.RAIN
        else:
            precip = PrecipitationType.CLEAR
            
        record = WeatherRecord(datetime.now(), temp, precip)
        self.add_record(record)
        return record