# Importamos el paquete completo
import utilities

# Usamos funciones del módulo matematicas
print("Suma: ", utilities.numbers.operations.sum(3245, 1876))
print("Promedio: ", utilities.estadisticas.average([3245, 1876, 12, 14, 125, 324]))
print("Máximo: ", utilities.estadisticas.maximo([3245, 1876, 3245, 1876, 12, 14, 125, 324]))


# Usamos funciones del módulo cadenas
text = "Python organiza código con paquetes"
print("Número de palabras: ", utilities.text.count_words(text))
print("Texto en mayúsculas: ", utilities.text.in_capital_letters(text))
print("Title: ", utilities.text.title(text))
print(utilities.text.frame("End the example"))

