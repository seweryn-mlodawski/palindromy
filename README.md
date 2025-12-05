# Palindrome Checker

## Opis projektu

Projekt zawiera funkcję `is_palindrome()`, która sprawdza, czy dany tekst jest palindromem.

Palindrom to słowo, które czytane od lewej do prawej i od prawej do lewej brzmi tak samo. 
Przykłady: "kajak", "potop", "Anna".

## Funkcjonalność

Funkcja:
- Przyjmuje jeden argument typu string
- Zwraca wartość boolean (True/False)
- Ignoruje wielkość liter (traktuje "A" i "a" jako to samo)
- Porównuje tekst z jego odwróconym wariantem

## Przykład użycia

def is_palindrome(word):
word_lower = word.lower()
reversed_word = word_lower[::-1]
return word_lower == reversed_word

print(is_palindrome("kajak")) # True
print(is_palindrome("potop")) # True
print(is_palindrome("Python")) # False
print(is_palindrome("Anna")) # True

