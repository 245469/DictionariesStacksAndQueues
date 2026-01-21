import json
import os

def load_votes(filename="voting.json"):
    """Wczytuje dane głosowania z pliku JSON lub tworzy pusty słownik jeśli plik nie istnieje."""
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            try:
                votes = json.load(file)
            except json.JSONDecodeError:
                votes = {}
    else:
        votes = {}
    return votes

def save_votes(votes, filename="voting.json"):
    """Zapisuje dane głosowania do pliku JSON."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(votes, file, indent=4, ensure_ascii=False)

def main():
    votes = load_votes()

    person_name = input("Podaj imię osoby, na którą głosujesz: ").strip()

    if person_name in votes:
        votes[person_name] += 1
    else:
        votes[person_name] = 1

    save_votes(votes)
    print(f"Oddano głos na {person_name}. Aktualne wyniki:")
    for name, count in votes.items():
        print(f"{name}: {count} głosów")

if __name__ == "__main__":
    main()