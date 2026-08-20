# Listas en Python: Las listas son ordenadas, modificables y permiten valores duplicados

frutas = ["Manzana","Platano","Pera","Kiwi"] # Tienen una posicion determinada
#Imprimiendo una lista
print(frutas)
print(type(frutas))

# si solo quieres un elemento
print(frutas[2])

#podemos modificar el valor
frutas[1] = "Banana"

print("###############")
for fruta in frutas:
    print(fruta)

print("###############")

lista = ["Rodolfo",33,"Coder","MMG"]
print(lista)
print(len(lista))

print("###############")
#Podemos incluir rangos para obtener la lista
print(frutas[0:2]) # Podemos print(frutas[:2])-> desde el inicio / print(frutas[1:])-> No tiene final

# para saber si existe un miembro en la coleccion
print("###############")
if("Manzana" in frutas):
    print("La Manzana esta dentro de frutas")

print("###############")

vehiculos = ["Auto","Moto","Scooter"]
print(vehiculos)
#Agregar un elemento a la lista
vehiculos.append("Cuatrimoto")
print(vehiculos)

print("###############")
#Insert
vehiculos.insert(1,"Avion") # Puedes considerar la posicion
print(vehiculos)

print("###############")
#Quitar elementos #Remove
vehiculos.remove("Avion")
print(vehiculos)

print("###############")
#Pop
vehiculos.pop(1)
print(vehiculos)

print("###############")
#Ordenando los elementos
vehiculos.sort() # Ordena de A hacia cualquier otro elemento
print(vehiculos)

print("###############")
#Ordenar elementos al rever que sort
vehiculos.reverse()
print(vehiculos)

print("###############")
#Unir listas
coleccion1 = [1,2,3,4]
coleccion2 = [5,6,7,8]

coleccionTotal = coleccion1 + coleccion2
print(coleccionTotal)













