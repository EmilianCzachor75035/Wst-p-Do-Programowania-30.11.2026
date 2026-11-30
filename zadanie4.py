#zadanie4
#Napisz program, który:
#A. Wylosuje „Twoją szczęśliwą liczbę”.
#B. Zdefiniuj tablicę, której elementami będą roczniki urodzenia wszystkich osób w grupie. Wylosuj szczęśliwy rocznik.

import random

a = random.randint(1, 100)
print(a)

lista = [2000, 2001, 2002, 2003, 2004, 2005]
b = random.choice(lista)
print(b)