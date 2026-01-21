def hotel_list(hotels):
    """
    Funkcja zwraca listę nazw hoteli oddzielonych przecinkiem
    """
    return ', '.join([hotel["name"] for hotel in hotels])

def avg_price(hotels):
    """
    Funkcja zwraca średnią cenę pokoju w hotelach, zaokrągloną do liczby całkowitej
    """
    total = sum(hotel["price"] for hotel in hotels)
    return round(total / len(hotels))

def main():
    hotels_in_Krakow = [
        {"name":"Sky","price":320.00},
        {"name":"Metropol","price":480.00},
        {"name":"New Port","price":420.00},
        {"name":"Aparthotel","price":390.00}
    ]

    hotels_in_Sopot = [
        {"name":"Focus","price":510.00},
        {"name":"Aqua","price":345.00},
        {"name":"La Boutique","price":390.00},
        {"name":"Marina","price":410.00}
    ]

    # Wyświetlamy listę hoteli
    print("Hotels in Krakow:", hotel_list(hotels_in_Krakow))
    krakow_avg = avg_price(hotels_in_Krakow)
    print("Average hotel price in Krakow:", krakow_avg)

    print("Hotels in Sopot:", hotel_list(hotels_in_Sopot))
    sopot_avg = avg_price(hotels_in_Sopot)
    print("Average hotel price in Sopot:", sopot_avg)

    # Porównanie średnich cen
    if krakow_avg < sopot_avg:
        cheaper_city = "Krakow"
    elif sopot_avg < krakow_avg:
        cheaper_city = "Sopot"
    else:
        cheaper_city = "Both cities have the same average price"

    print("Cheaper hotels in:", cheaper_city)

if __name__ == "__main__":
    main()