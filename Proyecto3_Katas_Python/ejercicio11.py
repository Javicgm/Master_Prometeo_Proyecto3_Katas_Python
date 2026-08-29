#Escribe un programa que pida al usuario que introduzca su edad.
# Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado
# (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.


def comprobar_edad(edad):
    if edad > 120 or edad < 0:
        raise ValueError("La edad introducida no es válida, por favor introduce una edad entre 0 y 120 años")
    return edad
# Creo la función para comprobar si el número introducido está dentro de los márgenes establecidos.

try:
    edad = float(input("¿Cuál es tu edad?"))
    comprobar_edad(edad)
    #Recoge el input del usuario y llama a la función.
except ValueError:
    print("La edad introducida no es válida, por favor introduce un número entre 0 y 120 años")
    #En caso de error, muestra un mensaje acorde.
else:
    print("Edad aceptada")
    #En caso de ser una edad aceptada, envía un mensaje de feedback al usuario.