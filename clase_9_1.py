# Matrices en juegos y imágenes

# Aplicación de matrices

# Ejemplo: Tablero de ajedrez
#Usaremos letra para representar las piezas:
# P para pión, R para torre, N para caballo (knight),
# B para alfil, Q para reina, K para rey
# Las piezas negras se representan con letras minusculas
# Las piezas blancas con Mayusculas

chess_board = [
    ['r','n','b','q','k','b','n','r'],
    ['p','p','p','p','p','p','p','p'],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    ['P','P','P','P','P','P','P','P'],
    ['R','N','B','Q','K','B','N','R']
]
print(chess_board)

chess_board[7][1]=0
chess_board[5][2]='N'
print(chess_board)

#Ejemplo de Tablero de Damas
#b representa negros y w blancos

chekers_board=[
    [0,'b',0,'b',0,'b',0,'b'],
    ['b',0,'b',0,'b',0,'b',0],
    [0,'b',0,'b',0,'b',0,'b'],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    ['w',0,'w',0,'w',0,'w',0],
    [0,'w',0,'w',0,'w',0,'w'],
    ['w',0,'w',0,'w',0,'w',0]
]
print(chekers_board)

# Aplicación de matrices a imagenes
# cada valor varia de 0(negro) al 255(blanco)
#Ejemplo: Representación de una imagen en escala de grises
# matriz de 5x5

# En este patron podria visualizarse como como una 'X' blanca 
# sobre un fondo negro si pudiera visualizarse
image= [
    [255,0,0,0,255],
    [0,255,0,255,0],
    [0,0,255,0,0],
    [0,255,0,255,0],
    [255,0,0,0,255],
]
print(image)
