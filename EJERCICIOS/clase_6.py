# Dominio de la función print: usos y formatos avanzados

print('Nunca pares de aprender')

#Uso de la coma en print
print('Nunca', 'pares', 'de', 'aprender')

#concatenar cadenas con el operador + 
print('Nunca' + 'pares' + 'de' + 'aprender')

# añadir un espacio dentro de las comillas para separar
print('Nunca ' + 'pares ' + 'de ' + 'aprender')

#Uso de sep, se usa como separador
print('Nunca', 'pares', 'de', 'aprender', sep="-")
print('Nunca', 'pares', 'de', 'aprender', sep=",")

#Uso de end, realiza un salto de linea, comienza en una nueva linea
print('Nunca', end='')
print('pares de aprender')

#Impresion de variables
frase='Nunca pares de aprender'
author='Platzi'

print('Frase:', frase, 'Author:', author)

#Uso de formato con f-strings
frase='Nunca pares de aprender'
author='Platzi'
print(f'Frase:{frase}, Author:{author}')

#Uso de formato con format
frase='Nunca pares de aprender'
author='Platzi'
print('Frase:{}, Author:{}'.format(frase, author))

#Impresión con formato especifico
valor = 3.14747
print('Valor:{:.3f}'.format(valor))
print('Valor:{:.1f}'.format(valor))

#Saltos de linea y caracteres especiales
print('Hola\nmundo')
# Secuencias de escape para cadena con comillas
print('Hola soy \'Jhonatan\'')
#Imprimir una ruta de archivo
print('C:\\Users\\Usuario\\Desktop\\archivo.txt')

