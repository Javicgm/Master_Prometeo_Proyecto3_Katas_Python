# Crea una función lambda que sume 3 a cada número de una lista dada.

numeros = [1, 3, 5, 7, 9]

print(list(map(lambda n: n + 3, numeros)))
# Esta función recoge la lista "numeros" y por cada número ("n") devuelve un resultado igual a "n" + 3.
