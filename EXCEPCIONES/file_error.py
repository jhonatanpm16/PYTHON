#Manejo de excepciones y Errores
import sys

try:
    f = open('D:\data engineer\PYTHON\EJERCICIOS\myfile.txt')
    s = f.readline()
    #i = int(s.strip())
except OSError as e:
    print('No se pudo encontrar el archivo, : ', e)
    print('Ha ocurrido un error')
except ValueError as e:
    print('Could not convert data to a integer.')
    print('Ha ocurrido un error')
except Exception as e:
    print(f'Unexpected {e=}, {type(e)=}')
    raise # forza a que lanze la excepcion