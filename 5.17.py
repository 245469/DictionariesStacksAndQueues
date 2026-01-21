import json

# Otwórz plik JSON w trybie odczytu z kodowaniem UTF-8
with open('cities.json', 'r', encoding='utf-8') as file:
    # Wczytaj dane z pliku JSON do zmiennej
    data = json.load(file)

# Wyświetl dane o miastach
for city in data:
    for key, value in city.items():
        print(f"{key}: {value}")
    print()  # pusty wiersz między miastami