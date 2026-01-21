import json

# Otwórz plik JSON w trybie odczytu z kodowaniem UTF-8
with open('dogs.json', 'r', encoding='utf-8') as file:
    data = json.load(file)  # wczytanie danych jako lista słowników

# Wyświetl informacje o psach młodszych niż 5 lat
print("Psy młodsze niż 5 lat:")
for dog in data:
    if dog.get("age", 0) < 5:  # sprawdzamy wiek, jeśli nie ma klucza 'age', przyjmujemy 0
        for key, value in dog.items():
            print(f"{key}: {value}")
        print()  # pusty wiersz między psami