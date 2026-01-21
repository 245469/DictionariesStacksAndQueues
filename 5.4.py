def main():
    winter_semester = {
        "math": 60,
        "programming": 30,
        "history": 15
    }

    # Obliczamy łączną liczbę godzin
    total_hours = sum(winter_semester.values())

    print(f"The total number of hours in the winter semester is {total_hours}")

if __name__ == "__main__":
    main()