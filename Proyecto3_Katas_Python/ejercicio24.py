# Calcula la diferencia total en los valores de una lista. Usa la función reduce().
from functools import reduce

entrada = [20, 5, 3, 2]

resultado = reduce(lambda total, siguiente_valor: total - siguiente_valor, entrada)

print(resultado)