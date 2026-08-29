""" Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra 
    en una tienda en línea, después de aplicar un descuento. El programa debe:

    a. Solicitar al usuario el precio original de un artículo.
    b. Preguntar si tiene un cupón de descuento (respuesta sí o no).
    c. Si la respuesta es sí, solicitar el valor del cupón de descuento.
    d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).
    e. Mostrar el precio final de la compra, considerando o no el descuento.
    f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones."""



def calcular_precio():
    try:
        precio_original = float(input("Escriba el importe original del artículo (Solo el número, por favor): "))
        # Recogemos el valor del producto con el input del usuario y lo tránsformamos en float.

    except ValueError:
        return "El precio debe ser un número váludo"
            # Si el input no es un número, detectamos el error y mostramos un mensaje al usuario.

    if precio_original <= 0:
        return "El precio debe ser un número válido"
            # Si el input es un número menor a 0, mostramos otro mensaje de error al usuario.

    else:
        try :
            cupon_descuento = input("¿Tiene algún cupón de descuento? (Sí/No) ").lower()
            precio_final = 0
                # Si el precio es correcto, pasamos a preguntat por el cupón de descuento.

            if cupon_descuento == "sí" or cupon_descuento == "si":
                # Si la respuesta es un sí, seguimos por está rama, preguntando el valor del cupón.
                valor_cupon = float(input("Escriba el valor del cupón "))
                if valor_cupon > 0 and valor_cupon <= 100:
                    precio_final = precio_original * (1 - valor_cupon / 100)
                    return f"El precio final de la compra es de {precio_final:.2f}€"
                    # Comprobamos qué el valor del cupón sea válido, es decir, un número entre 1 y 100. Si es un número válido, realizamos el cálculo y forzamos a mostrar dos decimales siempre.
                else:
                    return "El valor del cupón no es válido"
                    # Si el input introducido es un número, pero es inferior a 1 o superior a 100, lanzamos un mensaje de error.
            elif cupon_descuento == "no":
                return f"El precio final de la compra es de {precio_original:.2f}€"
                    # Si el usuario indica que no tiene descuento, devolvemos el precio final, forzando a mostrar dos decimales siemre.

            else:
                return "Respuesta inválida, por favor, responda Sí/No"
                    # Si el usuario responde algo diferente a sí o no, mostramos el siguiente mensaje de error.
        except ValueError:
            return "El valor del cupón debe ser un número"
                # Si el usuario introduce un input que no sea un núemero al valor del cupón, devolvemos este mensaje de error.

        
print(calcular_precio())