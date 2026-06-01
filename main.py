import sys
from datetime import datetime
from meteo_core import MeteoStation, WeatherRecord, PrecipitationType

def show_menu():
    print("\n" + "="*45)
    print(" 🌍 УНІВЕРСАЛЬНИЙ МЕТЕОАНАЛІЗАТОР v1.0")
    print("="*45)
    print("1. Показати всі метеозаписи")
    print("2. Додати запис вручну")
    print("3. 📡 Отримати реальну погоду (пошук за координатами)")
    print("4. Зберегти стан системи (Pickle)")
    print("5. Експортувати звіт (CSV)")
    print("0. Зберегти та вийти")
    print("="*45)

def main():
    station = MeteoStation()
    station.load_config()
    station.load_system_state()
    
    while True:
        show_menu()
        try:
            choice = input("Оберіть дію (0-5): ").strip()
            
            match choice:
                case "1":
                    records = station.get_all_records()
                    if not records:
                        print("\n[Info] База даних порожня.")
                    else:
                        print("\n--- Архів записів ---")
                        for r in records:
                            print(r)
                            
                case "2":
                    print("\n--- Додавання запису ---")
                    temp_str = input("Введіть температуру (°C): ")
                    if not temp_str:
                        raise ValueError("Температура не може бути порожньою!")
                    temp = float(temp_str) 
                    
                    print("Типи опадів: 1 - Ясно, 2 - Дощ, 3 - Сніг")
                    p_choice = input("Оберіть тип (1-3): ").strip()
                    if p_choice == "1": precip = PrecipitationType.CLEAR
                    elif p_choice == "2": precip = PrecipitationType.RAIN
                    elif p_choice == "3": precip = PrecipitationType.SNOW
                    else:
                        raise ValueError("Невідомий тип опадів! Введіть 1, 2 або 3.")
                        
                    record = WeatherRecord(datetime.now(), temp, precip)
                    station.add_record(record)
                    print(f"\n[Success] Запис додано: {record}")
                    
                case "3":
                    print("\n--- 📡 Отримання реальної погоди ---")
                    print("Натисніть Enter, щоб використати координати Вінниці за замовчуванням.")
                    lat_str = input("Введіть широту (наприклад, 49.23): ").strip()
                    lon_str = input("Введіть довготу (наприклад, 28.48): ").strip()
                    
                    # Якщо людина просто натисла Enter, підставляємо координати Вінниці
                    lat = float(lat_str) if lat_str else 49.2328
                    lon = float(lon_str) if lon_str else 28.481
                    
                    print(f"\n[System] Звернення до метеосупутника за координатами ({lat}, {lon})...")
                    record = station.fetch_live_weather(lat, lon)
                    print(f"[Success] Завантажено реальні дані: {record}")
                    
                case "4":
                    print()
                    station.save_system_state()
                    
                case "5":
                    print()
                    station.export_csv_report()
                    
                case "0":
                    print("\n[Info] Автозбереження перед виходом...")
                    station.save_system_state()
                    print("Завершення роботи. Сонячного дня! ☀️")
                    sys.exit(0)
                    
                case _:
                    print("\n[Warning] Невідома команда! Оберіть пункт від 0 до 5.")
                    
        except ValueError as e:
            print(f"\n❌ [Помилка валідації]: {e}")
            print("Система продовжує роботу. Будьте уважні при введенні чисел.")
        except Exception as e:
            print(f"\n🛑 [Критична помилка]: {e}")

if __name__ == "__main__":
    main()