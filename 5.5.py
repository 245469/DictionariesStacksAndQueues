def main():
    paragraph = "cat dog mouse cat rat cat mouse"

    # Tworzymy pusty słownik na liczbę wystąpień słów
    word_count = {}

    # Dzielimy tekst na słowa
    words = paragraph.split()

    # Zliczamy wystąpienia słów
    for word in words:
        if word in word_count:
            word_count[word] += 1  # jeśli słowo już jest w słowniku, zwiększamy licznik
        else:
            word_count[word] = 1   # jeśli słowa nie ma w słowniku, dodajemy je z licznikiem 1

    # Wyświetlamy wyniki
    for word, count in word_count.items():
        print(f"{word}: {count}")

if __name__ == "__main__":
    main()