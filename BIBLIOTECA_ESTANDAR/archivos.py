# #Metodos de archivos

# Escritura

with open('archivo.txt', 'w') as f:
    f.write('Hola mundo\n')
    f.writelines(['Hoy es un dia muy soleado\n', 'hace mucho calor\n'])
    

# Lectura
with open('archivo.txt', 'r') as f:
    contenido = f.read()
    print(contenido)