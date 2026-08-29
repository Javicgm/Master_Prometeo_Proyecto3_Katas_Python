# Crea una función lambda que sume elementos correspondientes de dos listas dadas.

lista1 = [2, 4, 6, 8, 10]
lista2 = [1, 3, 5, 7, 9]

resultado = list(map(lambda a, b: a + b, lista1, lista2))
    # Devuelve un listado con los resultados de la suma de los elementos correspondientes en cada lista

print(resultado)