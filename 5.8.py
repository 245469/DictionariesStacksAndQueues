def main():
    # Price list
    prices = {'milk': 1.49, 'butter': 2.09, 'juice': 1.19, 'bread': 1.99}

    # Shopping cart with quantities
    cart = {'juice': 3, 'bread': 1, 'milk': 2}

    # Obliczamy całkowity koszt
    total_cost = 0
    for item, quantity in cart.items():
        if item in prices:
            total_cost += prices[item] * quantity
        else:
            print(f"Warning: {item} is not in the price list!")

    # Wyświetlamy wynik
    print(f"Total cost of the shopping cart: ${total_cost:.2f}")

if __name__ == "__main__":
    main()