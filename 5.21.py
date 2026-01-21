import json

# Słownik z danymi o ulubionej książce/filmie
favorite = {
    "title": "Harry Potter and the Philosopher's Stone",
    "author": "J.K. Rowling",
    "year": 1997,
    "genre": "Fantasy",
    "pages": 223,
    "language": "English"
}

# Nazwa pliku JSON
file_name = "favourite.json"

# Zapis słownika do pliku JSON
with open(file_name, 'w', encoding='utf-8') as file:
    json.dump(favorite, file, indent=4)

print("Data has been written to", file_name)