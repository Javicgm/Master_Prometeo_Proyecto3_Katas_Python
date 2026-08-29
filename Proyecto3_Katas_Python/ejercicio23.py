# Concatena una lista de palabras. Usa la función reduce().
from functools import reduce
listado = ["Hola", "me", "llamo", "Javier"]

resultado = reduce(lambda frase, siguiente_palabra: frase + " " + siguiente_palabra, listado)
# La función reduce acumula las palabras de nuestra frase mientras llama a la función lambda en cada vuelta para añadir la siguiente palabra del listado indicado.


print(resultado)