# Escribe una función que tome una cadena de texto y un número entero n como parámetros
# y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().

texto = "Esto es una prueba para ver si el filtro funciona de manera correcta con diferentes números"
n = 4

def filtro(texto, n):
    palabras = texto.split()
    return list(filter(lambda palabra: len(palabra) > n, palabras))
# Esta función recoge los parametros de texto (La frase que queramos filtrar) y el número de letras que usaremos de filtro.
# primero dividimos el texto en sus diferentes palabras y con una función lambda filtramos todas las palabras del nuevo listado cuyo número de letras sea mayor a "n".
print(list(filtro(texto, n)))