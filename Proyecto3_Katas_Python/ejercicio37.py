# Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.

def momento_dia():
    hora = int(input("¿Qué hora es? "))
        # Recibe el input de la hora del usuario.
    if hora < 0 or hora > 23:
        return "Hora no válida"
        # Valida que la hora recibida sea posible.

    if hora >=7 and hora < 15:
        return "Es por la mañana"
    elif hora >= 15 and hora < 21:
        return "Es por la tarde"
    else:
        return "Es por la noche"

        # Si la hora es válida, la función comprueba en que márgen del día está y devuelve un texto informando al usuario.

print(momento_dia())