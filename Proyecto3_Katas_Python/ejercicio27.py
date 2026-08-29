# Crea una función que calcule el promedio de una lista de números.

listado_numeros = [2, 4, 6 ,8 ,10, 12, 32]

def promedio(listado):
    return sum(listado) / len(listado)
# La función calcula el total de la suma de una lista dada y lo divide por la longitud de la misma lista dada para sacar su promedio.

print(promedio(listado_numeros))