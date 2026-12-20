import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


class DisplayTests(unittest.TestCase):
    def setUp(self):
        script = Path(__file__).resolve().parents[1] / "SnakeGame.py"
        self.game = runpy.run_path(str(script))

    def test_ladder_feet_visible(self):
        with redirect_stdout(io.StringIO()) as output:
            self.game["printboard"](self.game["sandl"], 0)
        self.assertEqual(output.getvalue().count("[l]"), 9)

    def test_player_covers_ladder_foot(self):
        with redirect_stdout(io.StringIO()) as output:
            self.game["printboard"](self.game["sandl"], 5)
        self.assertEqual(output.getvalue().count("[l]"), 8)
        self.assertEqual(output.getvalue().count("[p]"), 1)

    def test_finish_prints_final_score_instead_of_empty_board(self):
        with patch("builtins.input", side_effect=["", ""]), patch("random.randint", side_effect=[5, 6]), redirect_stdout(io.StringIO()) as output:
            self.assertEqual(self.game["play"](), 101)
        self.assertEqual(output.getvalue().splitlines()[-2], "Position: 101")
