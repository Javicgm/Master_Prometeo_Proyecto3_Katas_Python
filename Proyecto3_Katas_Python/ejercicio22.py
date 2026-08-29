# Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().
from functools import reduce

valores = [2, 4, 6, 8 ,10, 12]

resultado = reduce(lambda total, siguiente_valor: total * siguiente_valor, valores)
# La función reduce se encarga de acumular el total y arrastrarlo en cada vuelta. Durante las vueltas, llama a la función lambda y esta multiplica el acumulado por el siguiente valor que le damos.

print(resultado)