# Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista.
# Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado;
# de lo contrario, lanza una excepción.

def buscador_de_nombres():
    listado_nombres_bruto = input("Introduce un listado de nombres: ")
        # Recoge el input del usuario.
    listado_nombres_split = listado_nombres_bruto.lower().split(",")
        # Divide el input del usuario, separando los diferentes nombres en base a las "," y lo convierte todo a mínuscula para unificar el listado con el nombre a buscar siempre.
    listado_nombres_final = list(map(lambda nombre: nombre.strip(), listado_nombres_split))
        # Elimina los espacios de separación tras la ",", para evitar el error en la búsqueda.
    nombre_a_buscar = input("Qué nombre quieres buscar?: ").lower()
        # Recoge el input del usuairo y lo convierte a minúscula para unificar la lista y el nombre a buscar.

    if nombre_a_buscar in listado_nombres_final:
        print("El nombre está en el listado")
            # Si el nombre aparece en el listado, se muestra el mensaje confirmandolo.
    else:
        raise ValueError()
            # Si el nombre no aparece, se prepara un error.


try:
    buscador_de_nombres()
except ValueError:
    print("El nombre no está en el listado")

