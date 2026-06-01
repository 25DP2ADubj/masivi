# programma p64
from random import randint
x = [0] * 100

elementu_skaits = int( input('Ievadi masīva elementu skaitu: ') )

#1
for k in range(elementu_skaits) :
    x[k] = randint(1, 1000) #Masīva elementu vērtību piešķiršana

#Masīva elementu vērtību izvadīšana uz ekrāna
for k in range(elementu_skaits) :
    print (f'{x[k]:4d}', end='') # izvadei ir 4 pozīcijas
print()

#2
z = 0
for k in range(elementu_skaits) :
    if x[k] % 2 == 1 :
        z = z + 1
print ('Nepāra skaitļi ir ',z)
input('Nospiež ENTER taustiņu')

#3
maz = x[0]
for k in range(1, elementu_skaits) :
    if x[k] < maz :
        maz = x[k]
print ('Mazāka masīva elementa vērtība ir ',maz)
input('Nospiež ENTER taustiņu')

#4
sum = 0
for k in range(elementu_skaits) :
    sum = sum + x[k]

print (f'Masīva elementu vidēja aritmētiska vērtība ir {sum/elementu_skaits:0.2f}')
