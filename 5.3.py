def main():
    translations = {
        'computer': 'komputer',
        'mouse': 'myszka',
        'keyboard': 'klawiatura',
        'printer': 'drukarka'
    }

    while True:
        word = input("Enter an English word to translate (or '0' to quit): ").lower()
        if word == '0':
            print("Exiting program.")
            break

        if word in translations:
            print(f"The Polish translation of '{word}' is: '{translations[word]}'\n")
        else:
            print(f"Translation for '{word}' is unavailable.\n")

if __name__ == "__main__":
    main()