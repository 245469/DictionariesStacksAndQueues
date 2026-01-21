import json
import requests

# 1. Pobranie danych z API NBP
url = "https://api.nbp.pl/api/exchangerates/rates/C/EUR/last/10/?format=json"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    
    # 2. Zapis danych do pliku euro.json
    with open("euro.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
    
    print("Data has been saved to euro.json\n")
    
    # 3. Wyświetlenie danych w tabeli
    print(f"{'Date':<15} {'Buying Rate':<15} {'Selling Rate':<15}")
    print("="*45)
    
    for rate in data["rates"]:
        date = rate["effectiveDate"]
        buying = rate["bid"]
        selling = rate["ask"]
        print(f"{date:<15} {buying:<15.4f} {selling:<15.4f}")

else:
    print("Error fetching data:", response.status_code)