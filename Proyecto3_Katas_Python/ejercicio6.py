# Escribe una función que calcule el factorial de un número de manera recursiva.


def factorial(n):
    # El factorial de N es N * (N-1) * (N-2)... hasta llegar a 1.
    # Por ello, mi función se llama a si misma con un número menor cada vez.
    if n < 0:
        # Los facotriales negativos no existen, al principio mi función daba error al recibir uno, así que investigué una forma de devolver un mensaje de error al usuario.
        raise ValueError("El valor no puede ser negativo")
    if n == 0:
        # Escribo la condición para que la función paré, a modo de freno. Sin esto, sería un bucle infinito ya que siempre buscaría un (n-1) más.
        return 1
    else: #Escribo la función que se encargará de calcular el resultado final, aquí es dónde busca todos los (n-1) existentes hasta que n = 0, gracias al paso anterior.
        #Cuando la función llega al final es cuando tiene todos los datos necesarios para calcular el dato final y devolverlo.
        return n * factorial(n - 1)

print(factorial(6))