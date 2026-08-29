# Crea una función que tome una lista de dígitos y devuelva el número correspondiente.
# Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().

from functools import reduce

digitos = [2, 4, 0, 8,]

resultado = reduce(lambda total, digito: total * 10 + digito, digitos)
# Esta función coge los datos de la lista "digitos" y uno a uno realiza la fórmula acumulando el total y sumando el siguiente digito para lograr el reusltado esperado.


print(resultado)