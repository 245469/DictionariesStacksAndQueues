def main():
    # Tworzymy słownik opisujący osobę
    person = {
        "name": "Marek",
        "surname": "Banach",
        "age": 25,
        "hobby": ["swimming","excursions"],
        "married": True,
        "phone": {"landline":"123444321","mobile":"777888999"}
    }

    # Wyświetlamy klucz, wartość i typ wartości
    for key, value in person.items():
        print(f"{key} : {value} (typ: {type(value).__name__})")

if __name__ == "__main__":
    main()