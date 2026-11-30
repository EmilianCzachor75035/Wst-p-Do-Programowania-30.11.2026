#zadanie2
#Stwórz moduł temperatura.py, który będzie zawierał trzy funkcje do przeliczania temperatur:
#1. c_to_f(celsius) funkcję, która przelicza temperaturę z Celsjusza na Fahrenheita z wzoru: F = C * 9/5 + 32
#2. f_to_c(fahrenheit) funkcję, która przelicza temperaturę z Fahrenheita na Celsjusza z wzoru: C = (F - 32) * 5/9
#3. ctok, która przelicza temperaturę z Celsjusza na Kelwiny wiedząc, że do temperatury w stopniach Celsiusa należy dodać 273.15 aby otrzymać temperaturę w stopniach Kelwina.
#Następnie w osobnym pliku (np. pogoda.py) zaimportuj moduł temperatura i użyj obu funkcji do przeliczenia temperatur:
#21 stopni Celsjusza na Fahrenheita.
#89 stopni Fahrenheita na Celsjusza.
#35 stopni Celsjusza na Kelwiny.
#Wyświetl wyniki na ekranie.

import temperatura

print(temperatura.c_to_f(21))
print(temperatura.f_to_c(89))
print(temperatura.ctok(35))