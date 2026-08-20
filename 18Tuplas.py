#Tuplas en python, coleccion ordenada e inmutable de elementos que permiten duplicados

#indice
tecnologias = ("Python","Java","C++","Javascript", "Java")
print(tecnologias)
print(tecnologias[2])

# Las tuplas pueden tener elementos duplicados
print(len(tecnologias))

# Como hacer una tupla de un solo elemento
print(type(tecnologias))

fruta = ("Manzana",) # para que sea considerado un tupla consideramos una coma al final, sino considera un string

tupla = ("Rodolfo",33,"Masculino")
print(tupla)
x,y,z = tupla
print(x,y,z)

# Las tuplas tambien se pueden concatenar
tupla1 = (1,2,3,4,4)# Se acepta que sean duplicados
tupla2 = (5,6,7,8)
tuplaTotal = tupla1 + tupla2
print(tuplaTotal)

# Como convertir un elemento a lista, luego devolverla a tupla

tuplaAmodificar = ("Python","Java","C++","Javascript", "Java","Go")
listaComodin = list(tuplaAmodificar)
print(listaComodin)
listaComodin.append("Reactjs")
print(listaComodin)

























