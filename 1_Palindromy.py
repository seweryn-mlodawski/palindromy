#zadanie palindromy
#plan:
#1. funkcja sprawdzajaca czy slowo jest palindromem
#na razie tekst bedzie wpiswywany na sztywno w kodzie

test_words = [
    "Kajak",
    "Potop",
    "Python",
    "Anna",
    "kokok",
    "madam",
]
print(f"\nTestowane słowa to: {test_words}")
def is_palindrome(word):
    """
    Funkcja sprawdza, czy tekst jest palindromem,
    ignoruje wielkość liter oraz znaki niebędące literami/cyframi.
    Argumenty:
        word (str): tekst do sprawdzenia (może zawierać spacje, interpunkcję, cyfry)
    Zwraca:
        bool: TRUE jeśli tekst jest palindromem, FALSE jeśli nie jest
    """
    # Zmiana tekstu na małe litery
    word_lower = word.lower()
    #Odwrócenie tekstu - slicing
    reversed_word = word_lower[::-1]
    # Porównanie oryginalnego i odwróconego tekstu
    return word_lower == reversed_word

print("\n--- Testowanie funkcji is_palindrome ---\n")
for test_word in test_words:            #iterujemy przez testowane słowa
    if is_palindrome(test_word):        #wywołujemy funkcję i sprawdzamy wynik
        print(f'"{test_word}" jest palindromem.\n')
    else:
        print(f'"{test_word}" NIE jest palindromem.\n')