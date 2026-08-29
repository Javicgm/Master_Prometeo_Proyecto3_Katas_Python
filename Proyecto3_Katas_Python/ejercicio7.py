# Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().


lista_tuplas = [("Javier", 24), ("María", 25), ("Pedro", 19)]

def conversor(lista):
    return str(lista)
# Creo una función que se encaga de convertir los elementos que recibe en strings.


print(list(map(conversor, lista_tuplas)))
#Utilizo map() para unir la función junto a la lista creada, ya que este ejecuta la función con cada tuplas de mi listado.