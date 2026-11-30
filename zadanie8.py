#zadanie8
#Sprawdź czy słowa: for, print, break, done, bad, są słowami kluczowymi

import keyword

lista = ["for", "print", "break", "done", "bad"]
for s in lista:
    print(s, keyword.iskeyword(s))