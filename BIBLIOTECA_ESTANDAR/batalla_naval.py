class Ship:
    def __init__(self, name, size):
        self.name = name
        self.size = size
        self.positions = []
        self.hits = 0
    
    def place_ship(self, start_row, start_col, direction, board):
        positions = []
        if direction == 'H':
            if start_col + self.size > len(board[0]):
                return False
            for i in range(self.size):
                if board[start_row][start_col + i] != ' ':
                    return False
                positions.append((start_row, start_col + i))
        elif direction == 'V':
            if start_row + self.size > len(board):
                return False
            for i in range(self.size):
                if board[start_row + i][start_col] != ' ':
                    return False
                positions.append((start_row + i, start_col))
        else:
            return False
        
        for pos in positions:
            board[pos[0]][pos[1]] = self.name[0]
        self.positions = positions
        return True
    
    def hit(self):
        self.hits += 1
        return self.hits == self.size
    
class Destroyer(Ship):
    def __init__(self):
        super().__init__('Destroyer', 2)
        
class Submarine(Ship):
    def __init__(self):
        super().__init__('Submarine', 3)
        
class Battleship(Ship):
    def __init__(self):
        super().__init__('Acorazado', 4)
        
class Player:
    def __init__(self, name):
        self.name = name
        self.board = [[' ' for _ in range(10)] for _ in range(10)]
        self.ships = []
        self.hits = [[' ' for _ in range(10)] for _ in range(10)]
        
    def place_ships(self):
        ships = [Destroyer(), Submarine(), Battleship()]
        for ship in ships:
            while True:
                try:
                    print(f"{self.name}, coloca tu {ship.name} de tamaño {ship.size}.")
                    start_row = int(input("Fila inicial: "))
                    start_col = int(input("Columna inicial: "))
                    direction = input("Dirección (H para horizontal, V para vertical): ").upper()
                    if ship.place_ship(start_row, start_col, direction, self.board):
                        self.ships.append(ship)
                        self.print_board(self.board)
                        break
                    else:
                        print("Posición no válida. Inténtalo de nuevo.")
                except ValueError:
                    print("Entrada inválida. Asegúrate de ingresar un número para la fila y la columna.")
                    
    def print_board(self, board):
        for row in board:
            print(' '.join(row))
        print()
        
    def attack(self, oponent):
        while True:
            print(f'{self.name}, Elije una posición para atacar.')
            row = int(input('fila: '))
            col = int(input('Columna: '))
            if 0 <= row < 10 and 0 <= col < 10:
                if oponent.board[row][col] == ' ':
                    print('Agua!')
                    self.hits[row][col] = 'A'
                    oponent.board[row][col] = 'A'
                    break
                elif oponent.board[row][col] != ' ':
                    print('Inpacto!')
                    self.hits[row][col] = 'T'
                    for ship in oponent.ships:
                        if (row, col) in ship.positions:
                            if ship.hit():
                                print(f'Hundido! Has undido el {ship.name}.')
                                break
                    oponent.board[row][col] = 'T'
                    break
                else:
                    print('Ya has atacado esta posición, elije otra.')
            else:
                print('Posición invalida, intenta de nuevo')
                
    def all_ships_sunk(self):
        return all(ship.hits == ship.size for ship in self.ships)
    
class battleShipGame:
    def __init__(self):
        self.player1 = Player('Jugador 1')
        self.player2 = Player('Jugador 2')
        
    def play(self):
        print('Bienvenido al juego de batalla naval!')
        print('Jugador 1 coloca sus barcos.')
        self.player1.place_ships()
        print('Jugador 2 coloca sus barcos.')
        self.player2.place_ships()
        
        current_player = self.player1
        oponent = self.player2
        
        while True:
            current_player.attack(oponent)
            if oponent.all_ships_sunk():
                print(f'{current_player.name} ha ganado el juego!')
                break
            current_player, oponent = oponent, current_player
            
# Crear una instancia del juego y jugar
game = battleShipGame()
game.play()