# Snakes and Ladders

[![Tests](https://github.com/Bharadwaj0902/snake-and-ladders/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Bharadwaj0902/snake-and-ladders/actions/workflows/tests.yml)

A single-player Python terminal game. Press Enter to roll a six-sided die and move across a 10 by 10 board. Reach or pass 100 to win.

## Demo preview

![Illustrated Snakes and Ladders board: roll five to climb to 95, then roll six to win at 101](./preview.svg)

An example of the terminal game’s board and two turns.

## Play

```sh
python SnakeGame.py
```

The board starts at **0** in the bottom-right corner. Each row runs from right to left. The top-left square is **99**. The game prints the final score when you cross the finish line.

| Symbol | Meaning |
| --- | --- |
| `[p]` | Player, displayed over any other marker |
| `[s]` | Snake head that sends the player down |
| `[l]` | Ladder foot that takes the player up |
| `[ ]` | Ordinary square |

## How a turn works

[SnakeGame.py](SnakeGame.py) stores nine pairs of squares. Each pair works in both directions, with one transition per turn. Landing on **5** takes you to **95**. Landing directly on **95** sends you back to **5**.

| Turn | Roll | Landing square | Result |
| --- | ---: | ---: | --- |
| 1 | 5 | 5 | Climb to 95 |
| 2 | 6 | 101 | Win with a score of 101 |

The game loop starts only when the file runs as a script. Importing it lets you use `issafe`, `printboard` and `play` independently.

## Run the tests

From the repository root, use Python 3.12 or 3.13. The suite uses only the standard library.

```sh
python -B -m unittest discover -s tests -v
```

[GitHub Actions](.github/workflows/tests.yml) runs the suite on both Python versions for pushes to `main` and pull requests.

[Game tests](tests/test_game.py) supply fixed dice rolls to reproduce complete games, verify the board layout and check all nine pairs in both directions. [Display tests](tests/test_display.py) check ladder visibility, player priority and the final score.
