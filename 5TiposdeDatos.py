#Tipos de datos en Python

#STRING
#Cadena de caracteres, como se desarrolla un string
comillasSimples ='Este es un texto'
comillasDobles ="Este es un texto"
comillasTriples = '''Comillas Triples''' # Las comillas triples devuelven el mismo mensaje que las dos anteriores

#Mostramos los mensajes
print(comillasSimples)
print(comillasDobles)
print(comillasTriples)

#NUMEROS

a=1 #Numero natural
b=3.14 #Flotante
c=5+2j # Numero imaginario
print(a)
print(b)
print(c)

#LISTAS
#coleccion ordenada de elementos, cada uno tiene una posicion, las listas son mutables
#cada posicion se llama indice

lista = [0,1,2,3,4,5,6,7,8,9]

#TUPLES
#Los elementos son immutables, sin embargo, tienen indice, son ordenadas
tupla =("a","b","c","d","e","f","g","h","i")

#DICCIONARIO
# es mutable, es una lista ordenada, los diccionarios son ordenados, se accede a traves de un indice, se puede acceder a cada uno de los pares
diccionario ={
    "nombre":"Rodolfo",
    "edad":33,
    "ciudad":"Arequipa",
    "nombre":"Jerick",
    "edad":25,
    "ciudad":"Cusco"
}

#CONJUNTOS
# Es lista desordenada, los elementos son unicos.
conjunto = {1,1,2,2,3}  # Deberia salir en el print 1,1,2,2,3
print(conjunto) #Los ordena pero los repite, esta es la salida {1, 2, 3}

#BOLEEANOS
#Pueden ser verdadero o falso
booleanoVerdadero = True
booleanoFalso = False



