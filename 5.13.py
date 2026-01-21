def evaluate_rpn():
    """
    Program odczytuje wartości liczbowe lub operatory z klawiatury
    i oblicza wartość wyrażenia w RPN korzystając ze stosu.
    Wprowadzenie "=" kończy obliczenia i wypisuje wynik.
    """
    stack = []

    print("Wpisuj liczby, operatory (+ - * /) lub '=' aby zakończyć.")

    while True:
        token = input(">>> ").strip()

        if token == "=":
            # Jeżeli w stosie jest dokładnie jedna wartość, to wypiszemy wynik
            if len(stack) == 1:
                result = stack.pop()
                print("Wynik:", result)
            else:
                print("Błąd: niepoprawne wyrażenie RPN.")
            break

        # Jeżeli token to operator
        elif token in {"+", "-", "*", "/"}:
            if len(stack) < 2:
                print("Błąd: za mało operandów dla operatora", token)
                continue

            b = stack.pop()
            a = stack.pop()

            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                # dzielenie zmiennoprzecinkowe
                stack.append(a / b)

        else:
            # próbujemy zamienić token na liczbę
            try:
                number = float(token)
                stack.append(number)
            except ValueError:
                print("Niepoprawny token:", token)


if __name__ == "__main__":
    evaluate_rpn()