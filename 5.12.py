def reverse_string_using_stack(text):
    """Odwraca ciąg znaków przy użyciu stosu."""
    stack = []  # tworzymy pusty stos
    
    # Wrzucamy wszystkie znaki na stos
    for char in text:
        stack.append(char)
    
    reversed_text = ""
    
    # Zdejmujemy znaki ze stosu i tworzymy odwrócony ciąg
    while stack:
        reversed_text += stack.pop()
    
    return reversed_text

def main():
    text = input("Wprowadź tekst do odwrócenia: ")
    reversed_text = reverse_string_using_stack(text)
    print("Odwrócony tekst:", reversed_text)

if __name__ == "__main__":
    main()
