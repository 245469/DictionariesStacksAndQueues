import json

# Tworzymy pusty słownik
product = {}

# Pobieramy dane od użytkownika
product["name"] = input("Enter product name: ")

# Cena jako float
while True:
    try:
        product["price"] = round(float(input("Enter product price (e.g., 12.99): ")), 2)
        break
    except ValueError:
        print("Please enter a valid number.")

# Status zapłaty jako boolean
while True:
    paid_input = input("Has the product been paid? (yes/no): ").strip().lower()
    if paid_input == "yes":
        product["paid"] = True
        break
    elif paid_input == "no":
        product["paid"] = False
        break
    else:
        print("Please enter 'yes' or 'no'.")

# Zapis danych do pliku JSON
with open("product.json", "w", encoding="utf-8") as file:
    json.dump(product, file, indent=4)

print("Product data has been saved to product.json")