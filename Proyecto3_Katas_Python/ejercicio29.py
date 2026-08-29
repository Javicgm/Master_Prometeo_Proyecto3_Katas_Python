# Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.

texto_prueba = "Javier González Mainar"

def enmascarar(variable):
    texto = str(variable)
        # Convierte el dato que le demos en str, para que sea texto.
    ocultos = "#" * len(texto[:-4])
        # Crea un numero de # igual a la longitud del texto - 4 y los almacena bajo la variable "ocultos"
    visibles = texto[-4:]
        # Guarda los últimos 4 caracteres del texto bajo la variable "visibles" eliminando los que deben ir ocultos.
    return ocultos + visibles
        # Junta los caracteres que hemos ocultado con los que queremos postrar visibles.
        
print(enmascarar(texto_prueba))