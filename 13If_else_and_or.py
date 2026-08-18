# Clase de condicionales if, else, elseif, or pass

#Declaramos variables
x = 10
y = 8
z = 10

if (x == z and x < y ):
    print("Una de las condiciones se ejecuto")
    print("x es igual a z")
    print("z es menor a y")
elif (y > z):
    print("y es mayor a z")
else:
    print("Ninguna condicion se ha cumplido")

print("########### Este es otro bloque de codigo #########")

# A continuacion realizamos otro bloque de codigo, con la base original, considerando un if anidado

if (x == z):
    print("X es igual a z")
    if (x < y):
        print("x es menor que y")
    else:
        print("x es mayor que y")
else:
    print("x es diferente de z")
