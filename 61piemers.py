# programma p61a 1. versija
diena = ['pirmdiena', 'otrdiena', 'trešdiena', 'ceturtdiena', 'piektdiena', 'sestdiena', 'svētdiena']

temperatūra = [0] * 7 # definējam masīvu ar 7 elementiem

# ievadam 7 masīva elementus
for numurs in range(7):
    temperatūra[numurs] = int(input('Ievadiet ' + diena[numurs] + 's gaisa temperatūru: '))

dienu_skaits = 0
for numurs in range(7):
    if temperatūra[numurs] > 25:
        dienu_skaits = dienu_skaits + 1

print('Nedēļas karstāko dienu skaits bija ', dienu_skaits)
