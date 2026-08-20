# For  en Python

palabra = "Python"

for letra in palabra:
    print(letra)


frutas = ["Manzana","Naranja","Kiwi","Platano"]

for fruta in frutas:
    print(fruta)
print("############################")

# Tenemos un break
nombre = ["Rodolfo","Johnson","Jerick"]

#Saltemos el nombre de Johnson
for nombre in nombre:
    if (nombre == "Johnson"):
        continue
    print(nombre)
else:
    print("Ya hemos terminado el bucle for")

print("############################")
#Usando un rango de numeros, # range
for i in range(10): # por defecto inicia en cero
    print(i)

print("############################")

for i in range(3,5):
    print(i)

print("############################")
for i in range(0,12,2):
    print(i)

# Como realizamos un bucle anidado
print("############################")
frutas = ["Manzana","Naranja","Kiwi","Platano"]
adjetivos = ["Saludable","Rica"]

for adjetivo in adjetivos:
    for fruta in frutas:
        print(adjetivo,fruta)

# Podemos omitir un fraccion de codigo
print("############################")
for i in range(10): # Evidentemente no se ejecuta nada
    pass


