# Juego de piedra papel o tijera
player_1 = input('elige del primer jugador: ')
player_2 = input('elige del segundo jugador: ')


if player_1 == 'piedra' and player_2 == 'tijera':
    print('El ganador es player 1')
elif player_1 == 'papel' and player_2 == 'piedra':
    print('El ganador es player 1')
elif player_1 == 'tijera' and player_2 == 'papel':
    print('El ganador es player 1')
else:
    print('El ganador es player 2')