# Author: Joann Baker
# GitHub username: GuessingFox
# Date: 06/05/2026
# Description: Unit Test for portfolio project AnimalGame to test valid moves for various pieces. To test if same color
#pieces can land on their own color or can capture opponent pieces.

import unittest

from AnimalGame import AnimalGame, Beluga, Axolotl, Wombat, Quokka

class UnitTestAnimalGame(unittest.TestCase):

    def start_up_status(self):
        """To test that at game startup, game status is set to 'UNFINISHED' and pieces in correct place"""

        game = AnimalGame()
        self.assertIsInstance(game._board['g1'], Beluga)
        self.assertIsInstance(game._board['b7'], Axolotl)
        self.assertEqual(game.get_game_state(), 'UNFINISHED')

    def test_player_turn(self):
        """To test that after player turn completes, color switches to opponet"""

        game = AnimalGame()
        move_piece = game.make_move('a1', 'a3') #beluga should make move
        self.assertTrue(move_piece)
        self.assertIsNone(game._board['a1'])
        self.assertIsInstance(game._board['a3'], Beluga)
        self.assertEqual(game._turn, 'AMETHYST')

    def test_valid_player_move_dist(self):
        """To test that a move made is valid for the distance required."""

        #Test orthogonal
        game = AnimalGame()
        game._board['b2'] = Beluga('TANGERINE')
        game._board['d3'] = Quokka('AMETHYST')
        self.assertTrue(game.make_move('b2', 'b4'))   #2 spaces vertical
        self.assertTrue(game.make_move('d3', 'c4'))   #1 diagonal space
        self.assertFalse(game.make_move('b4', 'b5'))  #1 space vertical

        #Test diagonal
        game._board['c1'] = Wombat('TANGERINE')
        game._board['b5'] = Axolotl('AMETHYST')
        self.assertTrue(game.make_move('c1', 'f4'))     #3 spaces diagonal
        self.assertTrue(game.make_move('b5', 'c6'))     #1 space vertical
        self.assertFalse(game.make_move('f4', 'd2'))    #2 spaces diagonal

    def test_capture_piece_status(self):
        """To test if piece capture works correctly."""

        game = AnimalGame()

        game._board['a1'] = Beluga('TANGERINE')
        game._board['a3'] = Wombat('AMETHYST')
        self.assertTrue(game.make_move('a1', 'a3')) #beluga pieces lands in square

        #Test if Tangerine beluga can land on tangerine wombat
        game._board['c3'] = Wombat('TANGERINE')
        self.assertFalse(game.make_move('a1', 'a3')) #beluga piece cannot land in square

    def test_win_status(self):
        """To test if win status works correctly."""

        game = AnimalGame()

        game._board['a3'] = Beluga('AMETHYST')
        game._board['a5'] = Quokka('TANGERINE')
        game._turn = 'AMETHYST'
        self.assertTrue(game.make_move('a3', 'a5'))
        self.assertEqual(game.get_game_state(), 'AMETHYST_WON')

    def test_piece_blocked(self):
        """Test if piece is blocked by opponent's piece and stops"""

        game = AnimalGame()

        #Sliding piece
        game._board['a2'] = Beluga('TANGERINE')
        game._board['d2'] = Quokka('TANGERINE')
        self.assertTrue(game.make_move('d2', 'd6'))
        self.assertFalse(game.make_move('d2', 'd5'))

        #Jumping piece
        game._board['a1'] = Beluga('AMETHYST')
        game._board['a2'] = Quokka('TANGERINE')
        self.assertTrue(game.make_move('a1', 'a3'))


if __name__ == '__main__':
    unittest.main()




