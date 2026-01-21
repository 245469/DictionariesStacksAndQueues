def main():
    store = {
        'Laptop': 15,
        'Desktop PC': 10,
        'Monitor': 25,
        'Keyboard': 50,
        'Mouse': 60,
        'External Hard Drive': 30,
        'Printer': 12,
        'Router': 20,
        'USB Flash Drive': 100,
        'Graphics Card': 8
    }

    # Wyświetlamy listę produktów i ich ilość
    print(f"{'Produkt':<20} {'Ilość':>5}")
    print('-' * 26)
    for product, quantity in store.items():
        print(f"{product:<20} {quantity:>5}")

    # Obliczamy całkowitą liczbę produktów
    total_products = sum(store.values())
    print('\nCałkowita liczba produktów w sklepie:', total_products)

if __name__ == "__main__":
    main()