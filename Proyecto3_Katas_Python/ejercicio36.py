""" Crea una función llamada procesar_texto
Procesa un texto según la opción especificada: contar_palabras, reemplazar_palabras o eliminar_palabra.
Código a seguir:
Crear una función contar_palabras que cuente el número de veces que aparece cada palabra en el texto y devuelva un diccionario.
Crear una función reemplazar_palabras para sustituir una palabra_original por una palabra_nueva en el texto y devolver el texto modificado.
Crear una función eliminar_palabra que elimine una palabra del texto y devuelva el texto sin ella.
Crear la función procesar_texto que reciba un texto, una opción ("contar", "reemplazar", "eliminar") y un número variable de argumentos según la opción elegida.
Caso de uso:
Verificar el funcionamiento completo de procesar_texto."""



def contar_palabras(texto):
    palabras = texto.split()
    contador = {}
        # Dividimos las palabras del texto dado y creamos un contador para acumular las veces que aparece cada palabra
    for palabra in palabras:
        if palabra not in contador:
            contador[palabra] = 1
            # Si la palabra no está en el contador, la crea con valor 1.
        else:
            contador[palabra] += 1
            # Si la palabra si existe, le suma 1 a su valor actual.
    return contador

def reemplazar_palabras(texto, palabra_a_reemplazar, palabra_remplazo):
    return texto.replace(palabra_a_reemplazar, palabra_remplazo)
            # Recibe el texto, la palabra que hay que reemplazar y la palabra de remplazo. Devuele el mismo texto con el reemplazo realizado.

def eliminar_palabra(texto, palabra_a_eliminar):
    return texto.replace(palabra_a_eliminar, "")
            # Recibe un texto y una palabra a eliminar, en este caso sistituye la palabra indicada por un vacío. Devuelve el resultado.

def procesar_texto(texto, opcion, *args):
    # La función recoge el texto, la opción a realizar y más argumentos en caso de que fueran necesarios para alguna de las opciones.
    if opcion == "contar":
        return contar_palabras(texto)
        # si la opción es contar, devuelve el resultado de la función contar_palabras con el texto indicado.

    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, args[0], args[1])
        # Si la opción elegida es reemplazar, llama a la función reemplazar_palabras y le envía el texto y los args necesarios para esta función.

    elif opcion == "eliminar":
        return eliminar_palabra(texto, args[0])
            # Si la opción es eliminar, llama a la función eliminar_palabra y le envía el texto y arg necesario para esta.

    else:
        return "Opción no válida"
            # Si la opción seleccionada es otra, mostramos este error al usuairo.


print(procesar_texto("Esto es una prueba", "contar"))
print(procesar_texto("Tu nota es un 10", "reemplazar", "10", "8.5"))
print(procesar_texto("Esto es una prueba", "eliminar", "prueba"))