def main():
    # Tworzymy listę słowników z krajami i populacją
    countries = [
        {"name": "Poland", "population": 38000000},
        {"name": "Germany", "population": 83000000},
        {"name": "France", "population": 67000000},
        {"name": "Italy", "population": 60000000},
        {"name": "Spain", "population": 47000000}
    ]

    # Wyświetlamy nagłówek tabeli
    print(f"{'COUNTRY':<10} {'POPULATION':>10}")

    # Wyświetlamy zawartość listy
    for country in countries:
        print(f"{country['name']:<10} {country['population']:>10}")

if __name__ == "__main__":
    main()