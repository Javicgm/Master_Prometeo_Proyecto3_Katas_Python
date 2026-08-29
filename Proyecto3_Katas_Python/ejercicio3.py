# Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros.
# La función debe devolver una lista con todas las palabras de la lista original que contengan 
# la palabra objetivo.

lista_palabras = ["Hola", "Javier", "Lista", "Pelota"]

def buscador_palabras(lista_palabras, objetivo):
    resultado = []
    for palabra in lista_palabras:
        if objetivo in palabra:
            resultado.append(palabra)
    return resultado
# Creo la función con una variable en la que guardar mi resultado y hago que la función recorra
# cada palabra del listado y compruebe si hay coincidencias entre la palabra de la lista y el 
# texto que le doy a la función, en caso de coincidencia lo añade al resulado para poder ser impreso.


print(buscador_palabras(lista_palabras, "e"))