def main():
    basic_data = {
        "name": "Barbara",
        "age": 21
    }

    advanced_data = {
        "status": "student",
        "married": False,
        "interest": ["reading", "swimming"]
    }

    # Łączymy oba słowniki w jeden
    person = {**basic_data, **advanced_data}

    # Wyświetlamy zawartość słownika
    for key, value in person.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()