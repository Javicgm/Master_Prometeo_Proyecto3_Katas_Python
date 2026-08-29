# Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.

listado_numeros = [2, 4, 6 ,8 ,10, 12, 6, 32, 2]

def localizar_duplicado(lista):
    listado = []
    # Este listado almacena los números la primera vez que aparecen
    for numero in lista:
        if numero in listado:
            return numero
        # Por cada número nuevo, comprobamos si ya está incluido en la lista, en caso de ser así, es el primer duplicado y nos lo devuelve. En caso de no estar en la lista pasa y lo añadimos a la misma.
        listado.append(numero)

print(localizar_duplicado(listado_numeros))