import csv

def main():
    # Wczytanie mapowania liter -> województwa
    province_letters = {}
    with open("province.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            letter = row["Letter"].upper()
            province = row["Name"]
            province_letters[letter] = province

    # Inicjalizacja liczników
    province_count = {province: 0 for province in province_letters.values()}

    # Wczytanie numerów rejestracyjnych z pliku
    with open("vehicle.txt", "r", encoding="utf-8") as f:
        for line in f:
            plate = line.strip().upper()
            if plate:
                first_letter = plate[0]
                if first_letter in province_letters:
                    province = province_letters[first_letter]
                    province_count[province] += 1
                else:
                    print(f"Unknown province for plate: {plate}")

    # Wyświetlenie wyników
    print("Number of vehicles per province:")
    for province, count in province_count.items():
        print(f"{province}: {count}")

if __name__ == "__main__":
    main()