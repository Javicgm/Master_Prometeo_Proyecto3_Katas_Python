#Dada una lista de números, obtén una nueva lista con el doble de cada valor.
# Usa la función map().

mi_lista = [1, 2, 3, 4, 12]
# Creo la lista de numeros para el ejercicio

def duplicar_valor(numero):
    return numero * 2
# Creo la función que duplicará cada número de mi lista

lista_final = map(duplicar_valor, mi_lista)
# Junto la función con la lista sobre la que tiene que actuar.

print(list(lista_final))
# Lo imprimo en formato lista para poder leerlo correctamente.