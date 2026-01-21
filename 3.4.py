import queue

def decimal_to_binary(n):
    if n == 0:
        return "0"
    
    stack = queue.LifoQueue()
    original_n = n  # zapamiętujemy oryginalną liczbę do wyświetlenia

    print(f"{'Division':<12} {'Remainder'}")
    
    while n > 0:
        remainder = n % 2
        stack.put(remainder)  # wstawiamy resztę na stos
        print(f"{n} / 2 = {n // 2}\t{remainder}")
        n = n // 2  # dzielimy liczbę przez 2

    # Tworzymy binarną reprezentację
    binary_number = ""
    while not stack.empty():
        binary_number += str(stack.get())

    print(f"Natural number: {original_n}")
    print(f"Binary number: {binary_number}")

if __name__ == "__main__":
    number = int(input("Enter a natural number: "))
    if number < 0:
        print("Please enter a natural number (0 or positive).")
    else:
        decimal_to_binary(number)