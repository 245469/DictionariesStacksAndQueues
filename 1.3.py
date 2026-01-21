def main():
    # Tworzymy słownik z informacjami o telefonie
    mobile = {
        "Marka": "Samsung",
        "Model": "Galaxy S23",
        "System operacyjny": "Android",
        "Pamięć RAM": "8 GB",
        "Pojemność baterii": "4000 mAh",
        "Kolor": "Czarny"
    }

    # Wyświetlamy zawartość słownika
    for key, value in mobile.items():
        print(f"{key} : {value}")

if __name__ == "__main__":
    main()