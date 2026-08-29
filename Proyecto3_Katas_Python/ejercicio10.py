# Escribe una función que reciba una lista de números y calcule su promedio.
# Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.

lista_numeros = [8, 3, 5, 6, 9, 6, 4, 7, 2]


def media(lista):
    if len(lista) == 0:
        raise ValueError("La lista está vacía")
    return round(sum(lista) / len(lista), 2)
    #Pongo un primer filtro para detectar si la lista está vacía o no.
try:
    resultado = media(lista_numeros)
    #Este paso ejecuta la función con la lista que hemos creado anteriormente.
except ValueError:
    print("No se puede calcular, la lista está vacía")
    # Si la función devuelve un error, mostramos este mensaje al usuario.
else:
    print("El promedio es: " + str(resultado))
    # Si no da error, se realiza el calculo y se muestra al usuario.
