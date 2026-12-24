"""Additional input and terminal-flow tests for the finished game."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import tictactoe as ttt


class TestTerminalGame(unittest.TestCase):
    def test_ask_square_retries_bad_taken_and_out_of_range_inputs(self):
        board = ["X"] + [ttt.EMPTY] * 8
        with patch("builtins.input", side_effect=["hello", "9", "0", "4"]), redirect_stdout(io.StringIO()) as output:
            choice = ttt.ask_square(board)
        self.assertEqual(choice, 4)
        self.assertIn("whole number", output.getvalue())
        self.assertIn("outside the board", output.getvalue())
        self.assertIn("already taken", output.getvalue())

    def test_two_player_game_reports_a_win(self):
        moves = ["0", "3", "1", "4", "2"]
        with patch("builtins.input", side_effect=moves), redirect_stdout(io.StringIO()) as output:
            result = ttt.play_game("2")
        self.assertEqual(result, "X")
        self.assertIn("Player X wins!", output.getvalue())

    def test_full_nonwinning_board_is_a_draw(self):
        board = list("XOXXOOOXX")
        self.assertIsNone(ttt.winner(board))
        self.assertTrue(ttt.is_draw(board))


if __name__ == "__main__":
    unittest.main(verbosity=2)
