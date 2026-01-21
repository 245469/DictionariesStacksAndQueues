import queue

def main():
    # Tworzymy kolejkę plików do wydruku
    files_to_print = queue.Queue()

    while True:
        print('1. Add file to print')
        print('2. Print file')
        print('0. Quit')
        menu = input('Select an option: ')

        if menu == '1':
            file_name = input('Enter file name to print: ')
            # dodajemy nowy plik na koniec kolejki
            files_to_print.put(file_name)
            print(f'File "{file_name}" added to print queue.\n')

        elif menu == '2':
            if not files_to_print.empty():  # jeśli kolejka nie jest pusta
                file_to_print = files_to_print.get()
                print(f'File "{file_to_print}" is currently being printed. Please wait!\n')
            else:
                print('Print queue is empty. No files to print.\n')

        elif menu == '0':
            print("Exiting program.")
            break

        else:
            print("Invalid option. Please choose 0, 1, or 2.\n")

if __name__ == "__main__":
    main()