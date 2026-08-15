print('Hello "World"')

ingles ="I am Rodolfo"

#Los saltos de linea, no generan problemas
multiples = """Hello
World
desde las 
comillas triples
"""

# Saber cuanto mide el string

palabra ="Murcielago"
print("La Palabra tiene:",len(palabra))

texto = "Este curso es de Fundamentos de Python"
#Vemos si la palabra Python esta incluida en la variable texto
estaIncluida = "Python" in texto
noEstaIncluida = "Javascript" not in texto # la consulta sera verdadero True
print(estaIncluida)
print(noEstaIncluida)


#Como convertimos a mayuscula
mayuscula = texto.upper()
print(mayuscula)

#como convertimos en minuscula
minuscula = texto.lower()
print(minuscula)

#que pasa si queremos eliminar espacios en el texto, muy util para las contraseñas
espacios = "        este es el texto      "
sinEspacios =espacios.strip()
print(sinEspacios)


