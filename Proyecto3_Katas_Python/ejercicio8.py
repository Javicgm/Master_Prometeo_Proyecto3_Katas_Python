# Escribe un programa que pida al usuario dos números e intente dividirlos.
# Si el usuario ingresa un valor no numérico o intenta dividir por cero, 
# maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.


numero1 = input("Escribe el número a dividir: ")
numero2 = input("Escribe el número por el que quieres dividirlo: ")

try:
   resultado = round(float(numero1) / float(numero2),2)
    #Calculo el resultado y convierto ambos inputs a float para comprobar posibles errores.
except ValueError:
    print("No se puede realizar esta operación, solo se pueden dividir numeros")
    # Escribo la respuesta en caso de que lo escrito por el usuario no sea un numero.
except ZeroDivisionError:
    print("No se puede dividir entre 0")
    # Escribo la respuesta en caso de que la división fuera entre 0
else:
    print(resultado)
    # Devuelvo el resultado de la operación en caso de que no hubiera errores.