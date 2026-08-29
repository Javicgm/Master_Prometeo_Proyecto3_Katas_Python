# Genera una función que, para un conjunto de caracteres,
# devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas.
# Las letras no pueden estar repetidas. Usa la función map().

conjunto = input("Escribe lo que quieras: ")
letras = set(conjunto)
# Recogo el input del usuario y lo separo en letras únicas, es decir, descarto las repetidas.

def tuplas(letra):
    return (letra.upper(), letra.lower())
# Creo la función que creara las tuplas con la Mayúscula y Minúscula.

print(list(map(tuplas, letras)))
#Junto todo en la función map() para que se ejecute en el orden correcto.