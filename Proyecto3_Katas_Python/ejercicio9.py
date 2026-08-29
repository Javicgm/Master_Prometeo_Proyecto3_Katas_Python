# Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo
# ciertas mascotas prohibidas en España. La lista de mascotas a excluir es 
# ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().

lista_excluida = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]

lista_mascotas = ["Perro", "Gato", "Tigre", "Iguana"]
# Creo la lista de mascotas excluidas y una lista de mascotas para probar la función.

def filtro(mascota):
    return mascota not in lista_excluida
#Creo una función que compruebe si la mascota que recibe está dentro de la liste de excluidas y deje pasar solo a las que no estén.


print(list(filter(filtro, lista_mascotas)))
#Junto la función y la lista a filtrar en el filter para que me devuelva las mascotas que sí están permitidas.