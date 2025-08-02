# Leer  un archivo linea por linea
'''with open('cuento.txt', 'r') as file:
    for lines in file:
        print(lines.strip())'''
        
# Leer todas las lineas en una lista
'''with open('cuento.txt', 'r') as file:
    lines = file.readlines()
    print(lines)'''
    
# Añadir texto
'''with open('cuento.txt', 'a') as file:
    file.write('\n\nBy:ChatGPT')'''
    
    
#Sobreescribir  el texto
'''with open('cuento.txt', 'w') as file:
    file.write('\n\nBy:chatGPT')'''
    
# contar las lineas
with open('cuento.txt', 'r') as file:
    lines = file.readlines()
    print(f'El archivo tiene {len(lines)} lineas')