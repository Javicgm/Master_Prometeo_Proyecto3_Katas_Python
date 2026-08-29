#Genera una función que calcule la diferencia entre los valores de dos listas.
# Usa la función map().

lista_1 = [2, 4, 6, 8]
lista_2 = [1, 3, 5, 7]

def diferencia(numero1, numero2):
    return numero1 - numero2


print(list(map(diferencia,lista_1, lista_2)))