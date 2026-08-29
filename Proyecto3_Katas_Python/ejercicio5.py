#Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5).
# La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado.
# Si es así, el estado será "aprobado"; de lo contrario, "suspenso".
# La función debe devolver una tupla que contenga la media y el estado.

notas = [8, 3, 5, 6, 9, 6, 4, 7, 2]


def evaluar(lista, nota_aprobado=5):
    media = round(sum(lista) / len(lista), 2)
    estado = ""
    # Creo la función y calulo la media de la lista, sumandola y dividiendola por su longitud. Además la redondeo a solo 2 decimales para que sea más visual.
    # Creo la variable "estado" vacía para modificarla en función del resultado de la función escrita a continuación.
    if media >= nota_aprobado:
        estado = "Aprobado"
    else:
        estado = "Suspenso"
    return(media, estado)


print(evaluar(notas, 5))