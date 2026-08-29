# Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario,
# devuelve un mensaje indicando que la persona no trabaja aquí.

empleados = [
    {"nombre": "Ana García", "puesto": "Desarrolladora"},
    {"nombre": "Luis Pérez", "puesto": "Diseñador"},
    {"nombre": "Marta Ruiz", "puesto": "Gerente"},
]

def buscador(lista, nombre):
    for empleado in lista:
        # Esta función dará una vuelta por cada empleado que hay en la lista.
        if empleado["nombre"] == nombre:
            # Si el parametro "nombre" de la lista coincide con el "nombre" que buscamos, nos devuelve el puesto de este en el listado.
            return empleado["puesto"]
    return "No está en el listado"
        # Si tras recorrer todo el lsitado el nombre no aparece, se lanza un mensaje avisando de que no está en el listado.


print(buscador(empleados, "Marta Ruiz"))