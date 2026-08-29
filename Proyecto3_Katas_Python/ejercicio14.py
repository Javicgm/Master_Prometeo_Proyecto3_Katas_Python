# Crea una función que retorne las palabras de una lista que comiencen con una letra en específico.
# Usa la función filter().

lista_palabras = ["Animal", "Azul", "Casa", "Árbol", "Perro"]

def filtro(palabras, letra):
    return list(filter(lambda palabra: palabra.lower().startswith(letra.lower()), palabras))
# Esta función filtra cada una de las palabras de una lista y las deja pasar en caso de empezar por la letra que le hayamos dado.
# Para evitar errores he decidido convertir siempre a minúscula la primera letra de cada palabra y la letra que hace de filtro.

print(filtro(lista_palabras, "c"))