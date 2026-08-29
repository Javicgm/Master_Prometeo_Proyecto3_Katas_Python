""" Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.
Reglas:
        0 - 69: insuficiente
        70 - 79: bien
        80 - 89: muy bien
        90 - 100: excelente
"""


def calificacion():
    nota = int(input("¿Cuál es tu calificación numérica? "))
    if nota < 0 or nota > 100:
        return "La nota introducida no es válida"
        # Consulta si la nota introducida es válida o no.

    if nota <= 69:
        return "Tu nota es un 'Insuficiente'"
    
    elif nota <= 79:
        return "Tu nota es un 'Bien'"

    elif nota <= 89:
        return "Tu nota es un 'Muy bien'"

    else:
        return "Tu nota es un 'Excelente'"
            # Si la nota es válida, la función la pasa por diferentes "if" hasta que el número encaja en una de las condiciones y devuelve un texto informando de la nota al usuario.

print(calificacion())