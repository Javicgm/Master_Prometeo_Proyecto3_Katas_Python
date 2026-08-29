""" Crea la clase Arbol
Define un árbol genérico con un tronco y ramas como atributos.
Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
Código a seguir:

    Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
        Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
        Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
        Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
        Implementar el método quitar_rama para eliminar una rama en una posición específica.
        Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y sus longitudes.
    Caso de uso:
        a. Crear un árbol.
        b. Hacer crecer el tronco una unidad.
        c. Añadir una nueva rama.
        d. Hacer crecer todas las ramas una unidad.
        e. Añadir dos nuevas ramas.
        f. Retirar la rama situada en la posición 2.
        g. Obtener información sobre el árbol. """


class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []
        # Creamos la clase Arbol y las propiedades que tendrá.

    def crecer_tronco(self):
        self.tronco = self.tronco + 1
        # La función actualiza el valor de la medida del tronco a su valor + 1.

    def nueva_rama(self, cantidad=1):
        for _ in range(cantidad):
            self.ramas.append(1)
            # La función añade 1 rama por el número que hayamos escrito en cantidad, en caso de no añadir número, se utilizará 1 por defecto.

    def crecer_ramas(self):
        for i in range(len(self.ramas)):
            self.ramas[i] = self.ramas[i] + 1
            # La función recorre todas las ramas creadas y actualiza su valor a su valor actual + 1.

    def quitar_rama(self, posicion):
        del self.ramas[posicion]
        # La función recoge la posición de la rama que queremos eliminar, la busca y la elimina.

    def info_arbol(self):
        return f"Longitud tronco: {self.tronco}, nº de ramas: {len(self.ramas)}, Longitud de ramas: {self.ramas}"
    # La función devuelve al usuario toda la información actualziada del aebol indicado.


arbol1 = Arbol()
arbol1.crecer_tronco()
arbol1.nueva_rama()
arbol1.crecer_ramas()
arbol1.nueva_rama(2)
arbol1.quitar_rama(2)
print(arbol1.info_arbol())