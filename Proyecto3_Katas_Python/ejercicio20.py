#Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int.
# Usa la función filter().

elementos = [1, "hola", 2, "mundo", 3, "42"]

resultado = list(filter(lambda elemento: isinstance(elemento, int), elementos))

print(resultado)