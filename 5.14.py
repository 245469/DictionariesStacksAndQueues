from collections import deque

def main():
    queue = deque()  # kolejka klientów
    ticket_number = 1  # numer biletu dla pierwszego klienta

    print("System obsługi klientów")
    print("Dostępne opcje:")
    print("1 - Dodaj nowego klienta")
    print("2 - Obsłuż następnego klienta")
    print("3 - Pokaż kolejkę")
    print("0 - Zakończ program")

    while True:
        choice = input("Wybierz opcję: ").strip()

        if choice == "1":
            queue.append(ticket_number)
            print(f"Klient dodany. Numer biletu: {ticket_number}")
            ticket_number += 1

        elif choice == "2":
            if queue:
                served = queue.popleft()
                print(f"Obsłużono klienta z numerem biletu: {served}")
            else:
                print("Brak klientów w kolejce.")

        elif choice == "3":
            if queue:
                print("Aktualna kolejka:", list(queue))
            else:
                print("Kolejka jest pusta.")

        elif choice == "0":
            print("Koniec programu.")
            break

        else:
            print("Niepoprawna opcja. Spróbuj ponownie.")

if __name__ == "__main__":
    main()