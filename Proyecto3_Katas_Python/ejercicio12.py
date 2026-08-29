# Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra.
# Usa la función map().

def contador(palabra):
    return len(palabra)
# Creo la función para contar las letras de cada palabra

frase = input("Escribe una frase: ")
palabras = frase.split()
# Recogo el input del usuario y divido la frase en sus diferentes palabras

print(list(map(contador, palabras)))
# Uno el input con la función para que devuelva la respuesrta al usuario.
