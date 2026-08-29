#Crea una función lambda que filtre los números impares de una lista dada.


numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 33]
resultado = list(filter(lambda numero: numero % 2 == 1, numeros))
# Esta funcion lambda compara el resto de los numeros tras dividirlos entre 2, si el resto es == 1, el numero es impar y el filtro lo deja pasar.
print(resultado)