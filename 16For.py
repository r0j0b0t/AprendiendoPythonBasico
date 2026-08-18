# Bucle for, poder recorrer distintas secuencias, tupla, dicccionario, etc
from os import kill

palabra = "Python"

for letra in palabra:
    print(letra)

# Probamos con una lista
frutas =["manzana","kiwi","naranja"]

for fruta in frutas:
    if (fruta =="kiwi"): #Cuando esta kiwi, no lo imprime y continua
        continue
    print(fruta)
else:
    print("Ya hemos terminado el bucle for")
















