def main():
    price_list = {
        'T-shirt': 19.99,
        'Jeans': 49.99,
        'Jacket': 89.99,
        'Sneakers': 59.99,
        'Hat': 15.99
    }

    # Wyświetlamy ceny przed zniżką
    print("Ceny przed zniżką:")
    print(f"{'Produkt':<15} {'Cena':>8}")
    print('-' * 23)
    for product, price in price_list.items():
        print(f"{product:<15} {price:>8.2f}")
    
    # Łączna wartość przed zniżką
    total_before = sum(price_list.values())
    print(f"\nŁączna wartość produktów przed zniżką: {total_before:.2f} zł")

    # Zastosowanie 10% rabatu
    for product in price_list:
        price_list[product] = round(price_list[product] * 0.9, 2)

    # Wyświetlamy ceny po zniżce
    print("\nCeny po 10% zniżce:")
    print(f"{'Produkt':<15} {'Cena':>8}")
    print('-' * 23)
    for product, price in price_list.items():
        print(f"{product:<15} {price:>8.2f}")

    # Łączna wartość po zniżce
    total_after = sum(price_list.values())
    print(f"\nŁączna wartość produktów po zniżce: {total_after:.2f} zł")

if __name__ == "__main__":
    main()