#zadanie6
#Napisz program „sekundnik", który przez określony przez użytkownika czas będzie wyświetlał liczbę sekund pozostałą do końca.

import time

t = int(input("Podaj czas w sekundach: "))
while t > 0:
    print(t)
    time.sleep(1)
    t -= 1
print(0)