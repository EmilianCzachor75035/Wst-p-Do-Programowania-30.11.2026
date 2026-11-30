#zadanie7
#Napisz skrypt, która obliczy ile dni upłynęło od ostatnich laboratoriów oraz ile czasu zostało do kolokwium (17.12.2024).
#Niech wynik wyświetli się w przystępny sposób z nazwą miesiąca.

import datetime

m = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"]

dzis = datetime.date.today()
lab = datetime.date(2024, 11, 26)
kol = datetime.date(2024, 12, 17)

d1 = (dzis - lab).days
d2 = (kol - dzis).days

print(f"Od ostatnich laboratoriów ({lab.day} {m[lab.month - 1]} {lab.year}) upłynęło {d1} dni.")
print(f"Do kolokwium ({kol.day} {m[kol.month - 1]} {kol.year}) zostało {d2} dni.")