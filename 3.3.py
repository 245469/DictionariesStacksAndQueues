import queue

def brackets_ok(expression):
    # Tworzymy stos LIFO
    stack = queue.LifoQueue() # tworzymy pusty stos
    
    # Mapowanie nawiasów zamykających na otwierające
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in expression:
        if char in "({[":
            stack.put(char)  # dodajemy nawias otwierający na stos
        elif char in ")}]":
            if stack.empty():  # brak odpowiadającego nawiasu otwierającego
                return False
            top = stack.get() # wyciągamy ostatni nawias z stosu
            if pairs[char] != top: # sprawdzamy, czy jest dopasowany
                return False

    # Jeśli stos jest pusty, wszystkie nawiasy się zamknęły poprawnie
    return stack.empty()

# Przykładowe wyrażenia
expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}"  # nawiasy poprawne
expression2 = "[(2+3]/4)"                 # nawiasy niepoprawne
expression3 = "(2-3*4+(5/6)"              # nawiasy niepoprawne

# Sprawdzanie wyrażeń
for i, expr in enumerate([expression1, expression2, expression3], start=1):
    if brackets_ok(expr):
        print(f"Expression {i}: brackets are OK")
    else:
        print(f"Expression {i}: brackets are NOT correct")