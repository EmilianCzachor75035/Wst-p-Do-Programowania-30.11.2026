#zadanie5
#Napisz program, który przeprowadzi losowanie "Dużego Lotka". Skrypt ma wylosować 6 kul spośród liczb 1 do 49. Wygeneruj listę 1 do 49 (range). Poszukaj informacji na temat random.sample() i zasymiluj losowanie totolotka.

import random

lista = list(range(1, 50))
wynik = random.sample(lista, 6)
print(wynik)