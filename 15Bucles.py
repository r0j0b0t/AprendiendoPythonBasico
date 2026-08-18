# Bucles en Python, While, repite condiciones, mientras una variable se repita

# i = 1
#
# while i < 10:
#     print(i)
#     i += 1

# Haciendo una table de multiplicar en python

numero = int(input("Ingrese el numero de la tabla de multiplicacion: "))
i = 0
# numero = 4, para prueba
while i <= 12:
    print("Mulplicando:",i," x ",numero," = ",i*numero)
    i += 1
    if( i == 5):
        continue
# Cuando deje de cumplir la condicion del while
else:
    print("Soy un mensaje de salida, despues de While")


