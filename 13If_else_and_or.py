#Condicionales

#If
x = 10
y = 20
z = 30

if (x>y):
    print("x es mayor que y")
elif (x == y):
    print("Ambos son iguales")
else:
    print("Ninguna de las codiciones anteriores se cumplio ")

print("############################")
a = "Python"
b = "Javascript"
c = "C++"
d = "Javascript"

if (b == d):
    print("Se cumplio la primera condicion")
    if(b == c):
        print("Se cumplio la segunda condicion")
    else:
        print("procedo a retirarme, no se cumplieron dos condiciones")
else:
    print("me estoy retirando definitivamente")

##Podemos colocar

if(c == d):
    pass # Permite que el programa puede avanzar, no ejecuta nada mas ni evalua