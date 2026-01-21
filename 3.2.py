import queue

def main():
    # Tworzymy stos odwiedzonych stron
    visited_websites = queue.LifoQueue()

    # Kilka wcześniej odwiedzonych stron
    visited_websites.put('instagram.com')
    visited_websites.put('uek.krakow.pl')
    visited_websites.put('microsoft.com')

    while True:
        website = input('Enter website name (0 for back): ')

        if website == '0':
            if visited_websites.empty():
                print("No more websites to go back to. Exiting.")
                break
            else:
                # Pobieramy ostatnio odwiedzony adres z kolejki (LIFO)
                website = visited_websites.get()
                print('<-- Going back to a previously visited website')
        elif website != "":
            # Dodajemy nowo odwiedzoną stronę do stosu
            visited_websites.put(website)

        # Wyświetlamy aktualnie odwiedzaną stronę
        print('You are currently viewing:', website)
        print()

if __name__ == "__main__":
    main()