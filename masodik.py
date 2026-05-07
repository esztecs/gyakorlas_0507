import sys


szamok = sys.argv

osszeg = 0
for i in szamok:
    try:
    osszeg += i
    except ValueError:
       logging warning f"Nem szám: {i}"



osszeg = sum(szamok)

print(f"Összeg: {osszeg}")
