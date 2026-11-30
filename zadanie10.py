#zadanie10
#Zdefiniuj 10cio elementową krotkę(tuple), której elementy są losowane z przedziału podanego przez użytkownika. Oblicz średnią geometryczną krotki.
#Aby obliczyć średnią geometryczną, możemy użyć wzoru:
#Średnia geometryczna = pierwiastek n-tego stopnia z (a1 * a2 * ... * an), gdzie n to liczba elementów w krotce, a a1, a2, ..., an to elementy krotki.

import random

a = int(input("Podaj początek przedziału: "))
b = int(input("Podaj koniec przedziału: "))

k = tuple(random.randint(a, b) for i in range(10))
p = 1
for x in k:
    p *= x

s = p ** (1 / len(k))
print(k)
print(s)