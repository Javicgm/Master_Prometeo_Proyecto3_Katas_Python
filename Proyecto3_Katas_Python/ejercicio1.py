# Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario
#  con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.

def contador_letras(texto):
    contadores = {}
    # Creo una variable para almacenar las diferentes letras y la información de cuantas veces han salido.
    for letra in texto:
        if letra == " ":
            continue
            # Evito que cuente los espacios ya que no son letras
        if letra not in contadores:
            contadores[letra] = 1
            # En caso de que la letra no exista en mi variable, la crea y le da el valor 1, ya que es la primera vez que aparece.
        else:
            contadores[letra] = contadores[letra] +1
            # Si la letra ya existe, simplemente suma 1 a su contador para actualizarlo
    return contadores

print(contador_letras("Me llamo Javier"))