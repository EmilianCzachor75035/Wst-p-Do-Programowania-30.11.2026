#zadanie1
#Stwórz moduł geometria.py, który będzie zawierał stałą PI oraz dwie funkcje do obliczeń geometrycznych:
#1. obwod_kola(promien) funkcję, która przyjmuje promień koła i zwraca jego obwód.
#2. pole_kola(promien) funkcję, która przyjmuje promień koła i zwraca jego pole.
#Użyj wartości PI = 3.14159 w obu funkcjach.
#Następnie w osobnym pliku (np. obliczenia.py) zaimportuj moduł geometria i wywołaj obie funkcje dla promienia o długości 16. Wypisz wyniki obliczeń na ekranie.

import geometria

r = 16
print(geometria.obwod_kola(r))
print(geometria.pole_kola(r))