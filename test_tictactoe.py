"""Tests for tictactoe.py. Put this file and test_positions.json next to tictactoe.py and run:
    python -m unittest -v test_tictactoe"""
import json
import unittest
from pathlib import Path

import tictactoe as ttt

POS = json.loads(Path(__file__).with_name("test_positions.json").read_text(encoding="utf-8"))
EMPTY = getattr(ttt, "EMPTY", " ")
ALL_LINES = {(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)}


def board(text):
    return [EMPTY if ch == "." else ch for ch in text]


class TestLines(unittest.TestCase):
    def test_eight_lines(self):
        got = {tuple(sorted(line)) for line in ttt.LINES}
        self.assertEqual(len(ttt.LINES), 8)
        self.assertEqual(got, ALL_LINES)


class TestWinner(unittest.TestCase):
    def test_positions(self):
        for case in POS["winner"]:
            with self.subTest(board=case["board"]):
                self.assertEqual(ttt.winner(board(case["board"])), case["winner"] or None)


class TestDraw(unittest.TestCase):
    def test_positions(self):
        for case in POS["draw"]:
            with self.subTest(board=case["board"]):
                self.assertEqual(ttt.is_draw(board(case["board"])), case["draw"])


class TestComputer(unittest.TestCase):
    def test_win_then_block_then_free(self):
        for case in POS["computer"]:
            with self.subTest(board=case["board"], expected=case["why"]):
                b = board(case["board"])
                move = ttt.computer_move(b.copy(), case["me"])
                self.assertIn(move, case["best"])

    def test_random_when_nothing_to_win_or_block(self):
        free = [c for c in POS["computer"] if c["why"] == "any free square"]
        case = max(free, key=lambda c: len(c["best"]))
        moves = {ttt.computer_move(board(case["board"]), case["me"]) for _ in range(60)}
        self.assertGreater(len(moves), 1, "with nothing to win or block, the move should be random")


if __name__ == "__main__":
    unittest.main(verbosity=2)
