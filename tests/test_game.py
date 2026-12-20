"""Drive the original CLI with deterministic rolls, without editing its game loop."""
import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import call, patch

GAME = Path(__file__).resolve().parents[1] / "SnakeGame.py"


def play(rolls):
    # Finite side effects make unexpected extra turns fail instead of blocking CI.
    output = io.StringIO()
    with patch("builtins.input", side_effect=[""] * len(rolls)) as prompt, \
            patch("random.randint", side_effect=rolls) as die, redirect_stdout(output):
        state = runpy.run_path(str(GAME), run_name="__main__")
    return state, output.getvalue(), prompt.call_count, die.call_args_list


class BoardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state = play([5, 5])[0]

    def test_every_snake_moves_down(self):
        with redirect_stdout(io.StringIO()):
            mapping = self.state["sandl"]
            self.assertEqual(len(mapping), 9)
            for head, tail in mapping.items():
                with self.subTest(head=head):
                    self.assertGreater(head, tail)
                    self.assertEqual(self.state["issafe"](mapping, head), tail)

    def test_every_ladder_moves_up(self):
        mapping = self.state["sandl"]
        self.assertEqual(len(set(mapping.values())), len(mapping))
        self.assertTrue(set(mapping).isdisjoint(mapping.values()))
        with redirect_stdout(io.StringIO()):
            for top, foot in mapping.items():
                with self.subTest(foot=foot):
                    self.assertEqual(self.state["issafe"](mapping, foot), top)

    def test_plain_squares_leave_position_unchanged(self):
        mapping = self.state["sandl"]
        special = set(mapping) | set(mapping.values())
        for square in range(101):
            if square not in special:
                self.assertEqual(self.state["issafe"](mapping, square), square)

    def test_board_size_and_player_position(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.state["printboard"](self.state["sandl"], 42)
        # Empty cells include an internal space, so keep them intact when splitting.
        rows = [row.replace("[ ]", "[_]").split() for row in output.getvalue().splitlines()]
        self.assertEqual([len(row) for row in rows], [10] * 10)
        self.assertEqual(rows[5][7], "[p]")
        self.assertEqual(output.getvalue().count("[p]"), 1)
        self.assertEqual(output.getvalue().count("[s]"), 9)

    def test_player_marker_takes_priority_over_snake(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.state["printboard"](self.state["sandl"], 95)
        first_row = output.getvalue().splitlines()[0].replace("[ ]", "[_]").split()
        self.assertEqual(first_row[4], "[p]")
        self.assertEqual(output.getvalue().count("[s]"), 8)


class GameTests(unittest.TestCase):
    def test_exact_finish_via_ladder(self):
        state, text, turns, rolls = play([5, 5])
        self.assertEqual((state["pos"], turns), (100, 2))
        self.assertEqual(rolls, [call(1, 6), call(1, 6)])
        self.assertIn("stepped in ladder", text)
        self.assertEqual(text.count("congrats you won the game"), 1)

    def test_overshoot_also_finishes(self):
        state, text, turns, _ = play([5, 6])
        self.assertEqual((state["pos"], turns), (101, 2))
        self.assertIn("congrats you won the game", text)

    def test_snake_then_ladder_in_one_game(self):
        # 0 -> 4 -> 9 (62) -> 65 (15) -> 20 (80) -> ... -> 100
        state, text, turns, _ = play([4, 5, 3, 5, 6, 6, 6, 2])
        self.assertEqual((state["pos"], turns), (100, 8))
        self.assertEqual(text.count("bitten by a snake"), 1)
        self.assertEqual(text.count("stepped in ladder"), 2)


if __name__ == "__main__":
    unittest.main()
