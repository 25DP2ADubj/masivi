# programma p62
masīvs = [0] * 1000

elementu_skaits = int( input('Ievadi virknes garumu: ') )

print ('Ievadi ',elementu_skaits,' skaitļus: ')
print()

for num in range(elementu_skaits) :
    masīvs[num] = int( input() )
print()

# meklē vismazāko elementu masīvā
maz = masīvs[0] #sākumā mazākais ir 1. masīva elements ar indeksu 0.

# salīdzinu veicam ar visiem sākot no 2. elementa, kuram ir indekss 1.
for num in range(1, elementu_skaits):
    if masīvs[num] < maz :
        maz = masīvs[num] # tad mainām mazāko (min) pret citu vērtību

print('Masīva mazākais elements ir:', maz)
