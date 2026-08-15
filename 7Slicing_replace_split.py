#Ind 0,1,2,3,4,5,6,7,8,9

texto = "Este un texto"

#Buscamos algo en especifico
print(texto[0])

#Tecnic slicing, permite poner un rango, siempre debemos contar uno demas.
print(texto[0:4])
print(len(texto))
print(texto[:13])

#Para reemplazar un texto
curso = "Este curso es de javascript"
print(curso.replace("javascript","python"))

#Para hacer flujos en un programa, lo que hace es separar a cada palabra del texto
textoDividido = texto.split(" ")
print(textoDividido)

texto2 = "Este texto tiene MAYUSCULA y minusculas y necesito encontrar ciertas palabras"
print("mayuscula" in texto2.lower())

