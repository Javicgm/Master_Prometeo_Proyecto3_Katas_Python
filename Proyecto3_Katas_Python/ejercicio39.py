# Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo")
# y datos (una tupla con los datos necesarios para calcular el área de la figura).
import math

def rectangulo(a, b):
    return f"El área del rectangulo es: {a * b}"
    # Creo una función que calcule el área del réctangulo y devuelva el resultado.

def circulo(r):
    return f"El área del círculo es: {math.pi * r ** 2}"
    # Creo una función que calcule el área del círculo y devuelva el resultado.

def triangulo(a, b):
    return f"El área del triángulo es: {a * b / 2}"
    #  Creo una función que calcule el área del triángulo y devuelva el resultado.

def calcular_area(figura, datos):
    if figura == "rectangulo":
        return rectangulo(datos[0], datos[1])

    elif figura == "circulo":
        return circulo(datos[0])

    elif figura == "triangulo":
        return triangulo(datos[0], datos[1])

    else:
        return "Los datos introducidos no son correctos"

    # La función recibe la información de la figura que es y los datos necesarios para calcular su área, según la figura indicada llama a la función correspondiente y le envía los datos recibidos en tuplas.

print(calcular_area("rectangulo", (2, 4)))
print(calcular_area("circulo", (5,)))
print(calcular_area("triangulo", (2, 6)))
    