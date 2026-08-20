x = 1 #Entero
y = 2.5 # flotante
z = 1j #imaginario o complejo

#Con type, podemos saber que tipo de dato es:
print(type(x))
print(type(y))
print(type(z))

positivo = 5.5
negativo = -5.5

imaginario = -5+1j

#Como hacer un casteo
xf = float(x) # xf obliga a x a ser flotante
print(xf)
print(type(xf))

yf = int(y) # Ahora obligamos a que sea entero
print(yf)
print(type(yf))

#Se puede castear numeros flotantes ?
entero = 5
flotante = 5.5

enteroComplejo = complex(entero)
flotanteComplejo = complex(flotante)

print(enteroComplejo)
print(type(enteroComplejo))

print(flotanteComplejo)
print(type(flotanteComplejo))

#Numeros aleatorios
#Como tener numeros aleatorios, importate la libreria

import random
print(random.randrange(1,10)) # output numero aleatorio entre 1 y 9










