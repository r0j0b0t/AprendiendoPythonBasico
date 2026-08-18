# Sentencia Match(coincidencia), busca en una lista la coincidencia, para definir un valor que no existe, usamos _

"""
dia =int(input("Ingresa el dia: "))

match dia:
    case 1:
        print("Lunes")
    case 2:
        print("Martes")
    case 3:
        print("Miercoles")
    case 4:
        print("Jueves")
    case 5:
        print("Viernes")
    case 6:
        print("Sabado")
    case 6:
        print("Domingo")
    case _:
        print("No coincide con ninguna de las anteriores opciones")
"""

# Ejemplo solicitado por el curso

dia_semana = str(input("Ingresa el dia: "))

match dia_semana:
    case "lunes":
        print("Levantarse a las 4:30 am")
        print("Lunes: Pecho, abdomen")
    case "martes":
        print("Levantarse a las 4:30 am")
        print("Martes: Pierna, abdomen")
    case "miercoles":
        print("Levantarse a las 4:30 am")
        print("Miercoles: brazo y biceps, abdomen")
    case "jueves":
        print("Levantarse a las 4:30 am")
        print("Jueves:Espalda, abdomen")
    case "viernes":
        print("Levantarse a las 4:30 am")
        print("Viernes,Pierna, abdomen")
    case "sabado":
        print("Levantarse a las 4:30 am")
        print("Sabado, Brazo y biceps, abdomen")
    case "domingo":
        print("Levantarse a las 4:30 am")
        print("Domingo,Espalda, abdomen")
    case _:
        print("Ha ingresado una opcion equivocada")









