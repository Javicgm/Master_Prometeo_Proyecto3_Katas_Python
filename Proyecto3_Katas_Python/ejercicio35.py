""" Crea la clase UsuarioBanco
Representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente.
Métodos: retirar_dinero, transferir_dinero, agregar_dinero.

    Código a seguir:
        Inicializar un usuario con nombre, saldo y un indicador (True o False) de cuenta corriente.
        Implementar retirar_dinero para sustraer dinero del saldo, lanzando un error si no es posible.
        Implementar transferir_dinero para transferir dinero desde otro usuario, lanzando un error en caso de fallo.
        Implementar agregar_dinero para aumentar el saldo del usuario.
    Caso de uso:
        a. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
        b. Agregar 20 unidades al saldo de Bob.
        c. Transferir 80 unidades de Bob a Alicia.
        d. Retirar 50 unidades del saldo de Alicia."""

class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente
        # Creamos la clase UsuarioBanco con todas las propiedades que tendrá al crearse.

    def inicializar(self):
        return f"Nombre del titular: {self.nombre}. Saldo de la cuenta: {self.saldo}. Cuenta corriente activa?: {self.cuenta_corriente}" 
            # Devolvemos al usuario toda la información sobre su cuenta.
    def retirada(self, cantidad):
        if (self.saldo - cantidad < 0):
            raise ValueError("No hay saldo suficiente")
            # Para realizar la retirada, el saldo final tras el retiro debe ser 0 o supeior, si no no permitimos hacerla.
        else:
            self.saldo = self.saldo - cantidad
            return f"La retirada ha sido realizada con éxito. Saldo actual: {self.saldo} "
            # Si el saldo final es superior o igual a 0 la transferencia se realzia con éxito, actualizando el saldo y mostrando un mensaje con el saldo actual.

    def tranferencia(self, receptor, cantidad):
            # Para realizar una transferencia, necesitamos saber a quién la queremos hacer y por qué cantidad.
        if (self.saldo - cantidad < 0):
            raise ValueError("No hay saldo suficiente")
            # Primero, comprobamos que hay saldo suficiente en la cuenta del emisor de la misma manera que la retirada.
        else:
            self.saldo = self.saldo - cantidad
            receptor.saldo = receptor.saldo + cantidad
            return f"La transferencia ha sido realizada con éxito."
            # Si el saldo es suficiente, se realiza la transferencia (Se ajustan las cuentas de emisor y receptor con el importe correspondiente) y se muestra el mensaje de éxito.

    def ingresar(self, cantidad):
        self.saldo = self.saldo + cantidad
        return f"El ingreso ha sido realizada con éxito. Saldo actual: {self.saldo}"
            # Se recoge la cantidad a ingresar y se suma al saldo actual de la cuenta, mostrando un mensaje de actualización de saldo.

alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)


try:
    print(bob.inicializar())
    print(alicia.inicializar())
    print(bob.ingresar(20))
    print(bob.tranferencia(alicia, 20))
    print(alicia.retirada(50))
    print(bob.inicializar())
    print(alicia.inicializar())


except ValueError as error:
    print(f"Operación fallida: {error}")