#colecciones: Set: colecciones no ordenadas (no se puede acceder por el indice)

frutas = {"Manzana","Pera","Mango","Mandarina","Pera"} # No se repite un elemento repetido
print(frutas)
print(len(frutas))
print(type(frutas))

print("###############################")
print("Manzana" in frutas)
print("Pera" not in frutas)

#a continuacion agregamos un elemento a la lista
frutas.add("Platano")
print(frutas)

#Update, sirve para agregar, listas, tuplas, conjuntos
frutasTropicales = {"Piña","Mango"}
frutas.update(frutasTropicales)
print(frutas)

#Eliminar
frutas.remove("Mango")
print(frutas)
print("#####")


#discard
frutas.discard("Pera")
print(frutas)

#Pop, elimina un elemento aleatorio
print("#####%%%%%")
frutas.pop()
print(frutas)

#Clear: Para eliminar todos los conjuntos
print("#####%%%%%")
frutas.clear()
print(frutas)

"""
conjunto ={"Python",156,True}
print(conjunto)
print(type(conjunto))

print("###############################")

for i in conjunto: # Los elementos no saldran en orden, son listas no ordenadas
    print(i)
print(type(conjunto))

"""
print("#####%%%%%")

a ={"a","b","c"}
b= {"c","d","e"}

# Union: la union
c = a.union(b)
print(c)

#Interseccion
i = a.intersection(b)
print(i)

#Diferencia
d = a.difference(b)
print(d)
















