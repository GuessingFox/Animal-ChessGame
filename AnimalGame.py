# Author: Joann Baker
# GitHub username: GuessingFox
# Date: 06/05/2026
# Description: Final project to make abstract board game applying object orienting programming, to set up the board,
#place pieces, validate the moveset of each piece, and provide a way to win.

class Piece:
    """"Class to set color of game pieces, the valid moves of pieces, the ways of moving (jumping & sliding), & direction of movemnt"""

    def __init__(self, color_id):
        """Sets attributes of color for two sides, Tangerine & Amethyst"""
        self._color_id = color_id

    def color_id(self):
        """Returns the color of the game piece"""
        return self._color_id

    def valid_move(self, start, end, board):
        """Checks if move is valid depending on piece."""
        return False

column_order =['a', 'b', 'c', 'd', 'e', 'f', 'g']

class Axolotl(Piece):
    """Subclass under parent class to describe how axolotl pieces move on board"""

    def __init__(self, color_id):
        self._color_id = color_id
        self._piece_name = 'axolotl'
        self._max_length = 1
        self._locomotion = 'jumping'
        self._direction = 'diagonal'

    def get_piece_name(self):
        """Returns the name of the piece"""
        return self._piece_name

    def get_movement_info(self):
        """Gets piece movement specifics"""
        return self._max_length, self._locomotion, self._direction

    def valid_move(self, start, end, board):
        """Defines valid piece movement"""

        y_coord_move = abs(column_order.index(start[0]) - column_order.index(end[0]))   # column difference
        x_coord_move = abs(int(start[1]) - int(end[1]))   # row difference
        return max(y_coord_move, x_coord_move) == 1 # any direction one sliding

class Beluga(Piece):
    """Subclass under parent class to describe how beluga piece moves on board"""

    def __init__(self, color_id):
        self._color_id = color_id
        self._piece_name = 'beluga'
        self._max_length = 2
        self._locomotion = 'jumping'
        self._direction = 'orthogonal'

    def get_piece_name(self):
        """Returns the name of the piece"""
        return self._piece_name

    def get_movement_info(self):
        """Gets piece movement specifics"""
        return self._max_length, self._locomotion, self._direction

    def valid_move(self, start, end, board):
        """Defines valid piece movement"""

        y_coord_move = abs(column_order.index(start[0]) - column_order.index(end[0]))
        x_coord_move = abs(int(start[1]) - int(end[1]))
        abs_y_coord = abs(y_coord_move)
        abs_x_coord = abs(x_coord_move)
        return (abs_y_coord == 2 and x_coord_move == 0) or (abs_x_coord == 2 and y_coord_move == 0) or (abs_y_coord == 1 and abs_x_coord == 1)

class Axolotl(Piece):
    """Subclass under parent class to describe how axolotl pieces move on board"""

    def __init__(self, color_id):
        self._color_id = color_id
        self._piece_name = 'axolotl'
        self._max_length = 1
        self._locomotion = 'jumping'
        self._direction = 'diagonal'

    def get_piece_name(self):
        """Returns the name of the piece"""
        return self._piece_name

    def get_movement_info(self):
        """Gets piece movement specifics"""
        return self._max_length, self._locomotion, self._direction

    def valid_move(self, start, end, board):
        """Defines valid piece movement"""

        y_coord_move = abs(column_order.index(start[0]) - column_order.index(end[0]))   # column difference
        x_coord_move = abs(int(start[1]) - int(end[1]))   # row difference
        return max(y_coord_move, x_coord_move) == 1 # any direction one sliding

class Wombat(Piece):
    """Subclass under parent class to describe how wombat pieces move on board, diagonal, sliding, 3"""

    def __init__(self, color_id):
        self._color_id = color_id
        self._piece_name = 'wombat'
        self._max_length = 3
        self._locomotion = 'sliding'
        self._direction = 'diagonal'

    def get_piece_name(self):
        """Returns the name of the piece"""
        return self._piece_name

    def get_movement_info(self):
        """Gets piece movement specifics"""
        return self._max_length, self._locomotion, self._direction

    def valid_move(self, start, end, board):
        """Defines valid piece movement"""

        y_coord_move = abs(column_order.index(start[0]) - column_order.index(end[0]))
        x_coord_move = abs(int(start[1]) - int(end[1]))
        return (y_coord_move == 3 and x_coord_move == 3) or (y_coord_move == 1 and x_coord_move == 0) or (y_coord_move == 0 and x_coord_move == 1)

class Quokka(Piece):
    """Subclass under parent class to describe how quokka piece move on board, orthogonal, sliding, 4"""

    def __init__(self, color_id):
        self._color_id = color_id
        self._piece_name = 'quokka'
        self._max_length = 4
        self._locomotion = 'sliding'
        self._direction = 'orthogonal'

    def get_piece_name(self):
        """Returns the name of the piece"""

        return self._piece_name

    def get_movement_info(self):
        """Gets piece movement specifics"""
        return self._max_length, self._locomotion, self._direction

    def valid_move(self, start, end, board):
        """Defines valid piece movement"""
        y_coord_move = abs(column_order.index(start[0]) - column_order.index(end[0]))
        x_coord_move = abs(int(start[1]) - int(end[1]))
        if y_coord_move == 0 and 1<= x_coord_move <= 4:
            return True
        if x_coord_move == 0 and 1<= y_coord_move <= 4:
            return True
        if y_coord_move == 1 and x_coord_move == 1:
            return True
        return False

class AnimalGame:

    def __init__(self):

        self._board = {}                    #Initialize empty board
        self._begin_state()
        self._game_state = 'UNFINISHED'     # Current game state
        self._turn = 'TANGERINE'            # Starting player

    def _begin_state(self):
        """Sets up board and pieces"""

        self._board['a1'] = Beluga('TANGERINE')
        self._board['b1'] = Axolotl('TANGERINE')
        self._board['c1'] = Wombat('TANGERINE')
        self._board['d1'] = Quokka('TANGERINE')
        self._board['e1'] = Wombat('TANGERINE')
        self._board['f1'] = Axolotl('TANGERINE')
        self._board['g1'] = Beluga('TANGERINE')

        self._board['a7'] = Beluga('AMETHYST')
        self._board['b7'] = Axolotl('AMETHYST')
        self._board['c7'] = Wombat('AMETHYST')
        self._board['d7'] = Quokka('AMETHYST')
        self._board['e7'] = Wombat('AMETHYST')
        self._board['f7'] = Axolotl('AMETHYST')
        self._board['g7'] = Beluga('AMETHYST')

    def get_game_state(self):
        """Returns game state, UNFINISHED, AMETHYST_WON, TANGERINE_WON"""
        return self._game_state

    def make_move(self, start, end):
        """Check if space is occupied to capture opponet piece, win, or not to land on own color. If piece is sliding,
        check if another piece is blocking it. Make move if valid."""

        if self._game_state != 'UNFINISHED':
            return False

        if start not in self._board or self._board[start] is None:
            return False

        piece = self._board[start]

        #Checks turn and turn color is correct
        if self._turn == 'TANGERINE' and piece.color_id() != 'TANGERINE':
            return False
        if self._turn == 'AMETHYST' and piece.color_id() != 'AMETHYST':
            return False

        if not piece.valid_move(start, end, self._board):
            return False

        target = self._board.get(end)

        if target and target.color_id() == self._turn:
            return False

        #Check if sliding piece is blocked
        if isinstance(piece, Wombat) or isinstance(piece, Quokka):
            if not self._path_clear(start, end):
                return False

        square_captured = self._board.get(end)

        #check if move capture quokka for win
        if isinstance(square_captured, Quokka):
            self._game_state = 'TANGERINE_WON' if square_captured.color_id() == 'AMETHYST' else 'AMETHYST_WON'

        self._board[end] = piece        # Move piece to destination
        self._board[start] = None
        if self._turn == 'TANGERINE':
            self._turn = 'AMETHYST'
        else:
            self._turn = 'TANGERINE'

        return True

    def _path_clear(self, start, end):
        """For sliding pieces, check if piece blocking path and stop if there is"""

        begin_col = column_order.index(start[0])
        begin_row = int(start[1])
        end_col = column_order.index(end[0])
        row_end = int(end[1])

        y_coord = end_col - begin_col
        x_coord = row_end  - begin_row


        step_column = 0 if y_coord == 0 else (1 if y_coord > 0 else -1)
        step_row = 0 if x_coord == 0 else (1 if x_coord > 0 else -1)

        column = begin_col + step_column
        row = begin_row + step_row

        while column != end_col or row != row_end:
            position = column_order[column] + str(row)
            if self._board.get(position) is not None:
                return False
            column += step_column
            row += step_row

        return True

    def print_board(self):
        """Prints board out for debugging"""

        for row in range(7, 0, -1):
            line = str(row) + "  "
            for column in range(7):
                square = column_order[column] + str(row)
                piece = self._board.get(square)
                if piece:
                    line += piece.get_piece_name() + "    "
                else:
                    line += ".         "
            print(line)
        print("   a             b        c         d         e         f        g")



