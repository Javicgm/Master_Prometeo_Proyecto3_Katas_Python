# Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes
# (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.

estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 73},
    {"nombre": "Marta", "edad": 21, "calificacion": 90},
]

resultado = list(filter(lambda estudiante: estudiante["calificacion"] >= 90, estudiantes))
# Creo una función lambda que devuelve un listado con todos los datos de los estudiantes cuya variable "calificación" sea mayor o igual a 90. utilizando el listado "estudiantes"

print(resultado)