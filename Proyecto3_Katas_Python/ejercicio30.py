# Crea una función que determine si dos palabras son anagramas,
# es decir, si están formadas por las mismas letras pero en diferente orden.


def anagrama(a, b):
    if sorted(a) == sorted(b):
        return ("Estas palabras son anagramas")
            # Reordena las palabras por orden alfábetico, ya que si son anagramas, ambas serán exactamente iguales al reordenarlas.
            # Si coiniden, nos devuelve una frase confirmandolo.
    else:
        return ("Estas palabras no son anagramas")
            # En caso de no coincidir, nos devuelve una frase advirtiendo que no lo son


print(anagrama("roma", "amor"))